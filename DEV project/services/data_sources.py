from dataclasses import dataclass
from functools import lru_cache
from typing import List, Optional, Dict, Any
import csv
import io
import os
import requests

ZILLOW_API_KEY = os.getenv('ZILLOW_API_KEY', '')
RAPIDAPI_KEY = os.getenv('RAPIDAPI_KEY', '')
RAPIDAPI_HOST = os.getenv('RAPIDAPI_HOST', 'zillow56.p.rapidapi.com')
FALLBACK_LISTINGS_URL = os.getenv(
    'FALLBACK_LISTINGS_URL',
    'https://vincentarelbundock.github.io/Rdatasets/csv/MASS/Boston.csv'
)
FALLBACK_PRICE_MULTIPLIER = float(os.getenv('FALLBACK_PRICE_MULTIPLIER', '10000'))

# Debug info for UI
LAST_SEARCH_DEBUG: Dict[str, Any] = {"endpoint": None, "params": None, "status": None, "error": None}

# Pre-baked preset markets so the fallback dataset feels nationwide
PRESET_MARKETS: List[Dict[str, Any]] = [
    {"state": "CA", "city": "San Francisco", "zipcode": "94102", "lat": 37.779, "lon": -122.419, "street": "Market St"},
    {"state": "CA", "city": "San Diego", "zipcode": "92101", "lat": 32.715, "lon": -117.161, "street": "Harbor Dr"},
    {"state": "TX", "city": "Austin", "zipcode": "78701", "lat": 30.267, "lon": -97.743, "street": "Congress Ave"},
    {"state": "TX", "city": "Dallas", "zipcode": "75201", "lat": 32.776, "lon": -96.797, "street": "Main St"},
    {"state": "FL", "city": "Miami", "zipcode": "33130", "lat": 25.77, "lon": -80.19, "street": "Brickell Ave"},
    {"state": "FL", "city": "Orlando", "zipcode": "32801", "lat": 28.538, "lon": -81.379, "street": "Magnolia Ave"},
    {"state": "NY", "city": "New York", "zipcode": "10001", "lat": 40.748, "lon": -73.985, "street": "5th Ave"},
    {"state": "NY", "city": "Rochester", "zipcode": "14604", "lat": 43.156, "lon": -77.608, "street": "East Ave"},
    {"state": "AZ", "city": "Phoenix", "zipcode": "85004", "lat": 33.448, "lon": -112.074, "street": "Jefferson St"},
    {"state": "AZ", "city": "Scottsdale", "zipcode": "85251", "lat": 33.494, "lon": -111.926, "street": "Camelback Rd"},
]

@dataclass
class Property:
    id: str
    address: str
    city: str
    state: str
    zipcode: str
    lat: float
    lon: float
    price: float
    beds: int
    baths: float
    area_sqft: int
    year_built: Optional[int]


def _search_listings_zillow_via_rapidapi(city: str, state: str, max_results: int) -> List[Property]:
    if not RAPIDAPI_KEY:
        return []

    # This uses a common Zillow endpoint available on RapidAPI. Exact schema may vary by provider.
    # Users must supply RAPIDAPI_KEY via environment and agree to provider terms.
    base = f"https://{RAPIDAPI_HOST}"
    # Try provider-specific paths in order of likelihood (broad sweep for this host)
    loc = f"{city}, {state}"
    search_paths = [
        (f"{base}/custom_ag/search_by_location", {"location": loc, "status": "forSale", "page": "1"}),
        (f"{base}/custom_ag/search_by_location", {"location": loc}),
        (f"{base}/custom_ag/search_by_location", {"query": loc}),
        (f"{base}/custom_ag/search", {"location": loc, "status": "forSale", "page": "1"}),
        (f"{base}/custom_ag/search", {"location": loc, "page": "1"}),
        (f"{base}/custom_ag/search", {"query": loc}),
        (f"{base}/custom_ag/search_city_state", {"city": city, "state": state}),
        (f"{base}/custom_ag/searchByLocation", {"location": loc}),
        (f"{base}/custom_ag/search-location", {"location": loc}),
        (f"{base}/searchByLocation", {"location": loc}),
        (f"{base}/search-location", {"location": loc}),
        (f"{base}/properties/search", {"city": city, "state": state}),
        (f"{base}/listings/search", {"city": city, "state": state}),
        (f"{base}/search", {"city": city, "state": state}),
        (f"{base}/search", {"location": loc}),
    ]
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": RAPIDAPI_HOST,
    }

    data = None
    for url, params in search_paths:
        try:
            response = requests.get(url, headers=headers, params=params, timeout=20)
            if response.status_code >= 400:
                LAST_SEARCH_DEBUG.update({"endpoint": url, "params": params, "status": response.status_code, "error": response.text[:300]})
                continue
            data = response.json()
            LAST_SEARCH_DEBUG.update({"endpoint": url, "params": params, "status": response.status_code, "error": None})
            break
        except Exception as e:
            LAST_SEARCH_DEBUG.update({"endpoint": url, "params": params, "status": None, "error": str(e)[:300]})
            continue
    if data is None:
        return []

    results: List[Property] = []
    # Normalize possible array locations
    if isinstance(data, list):
        homes = data
    else:
        homes = (
            data.get("results")
            or data.get("data")
            or data.get("properties")
            or data.get("items")
            or data.get("listings")
            or []
        )
    for i, item in enumerate(homes[:max_results]):
        try:
            addr = item.get("address") or item.get("streetAddress")
            if not addr and isinstance(item.get("PropertyAddress"), dict):
                pa = item.get("PropertyAddress")
                addr = pa.get("streetAddress")
            results.append(
                Property(
                    id=str(item.get("zpid") or item.get("id") or item.get("PropertyZPID") or i),
                    address=addr or "",
                    city=(item.get("city") or (pa.get("city") if isinstance(item.get("PropertyAddress"), dict) else city) or city),
                    state=(item.get("state") or (pa.get("state") if isinstance(item.get("PropertyAddress"), dict) else state) or state),
                    zipcode=str(item.get("zipcode") or item.get("zipCode") or (pa.get("zipcode") if isinstance(item.get("PropertyAddress"), dict) else "") or ""),
                    lat=float(item.get("latitude") or item.get("lat") or 0.0),
                    lon=float(item.get("longitude") or item.get("lng") or 0.0),
                    price=float(item.get("price") or item.get("unformattedPrice") or item.get("Price") or item.get("zestimate") or 0.0),
                    beds=int(item.get("bedrooms") or item.get("Bedrooms") or item.get("beds") or 0),
                    baths=float(item.get("bathrooms") or item.get("Bathrooms") or item.get("baths") or 0.0),
                    area_sqft=int(item.get("livingArea") or item.get("Area(sqft)") or item.get("area") or 0),
                    year_built=(int(item.get("yearBuilt")) if str(item.get("yearBuilt") or "").isdigit() else None),
                )
            )
        except Exception:
            # Skip malformed rows gracefully
            continue

    return results


@lru_cache(maxsize=1)
def _load_fallback_dataset() -> List[Property]:
    """
    Downloads the open Boston housing dataset once and transforms it into faux nationwide listings.
    This serves as a deterministic, key-less data source so the app still feels alive without RapidAPI.
    """
    try:
        response = requests.get(FALLBACK_LISTINGS_URL, timeout=20)
        response.raise_for_status()
    except Exception as exc:
        LAST_SEARCH_DEBUG.update({
            "endpoint": FALLBACK_LISTINGS_URL,
            "params": None,
            "status": None,
            "error": f"fallback_fetch_failed: {exc}",
        })
        return []

    reader = csv.DictReader(io.StringIO(response.text))
    listings: List[Property] = []
    presets = PRESET_MARKETS or [{"state": "MA", "city": "Boston", "zipcode": "02108", "lat": 42.36, "lon": -71.05, "street": "Beacon St"}]

    for row in reader:
        try:
            idx = (int(row.get("rownames") or 0) - 1) % len(presets)
            preset = presets[idx]
            rooms = float(row.get("rm") or 0.0)
            zoning = float(row.get("zn") or 0.0)
            distance = float(row.get("dis") or 0.0)
            age = float(row.get("age") or 0.0)
            medv = float(row.get("medv") or 0.0)

            price = max(90000.0, medv * FALLBACK_PRICE_MULTIPLIER)
            beds = max(1, min(6, int(round(max(rooms - 1, 2)))))
            baths = round(max(1.0, rooms / 2.2), 1)
            area_sqft = int(900 + rooms * 320 + zoning * 4)
            year_built = int(max(1945, 2025 - min(110, int(round(age)))))
            lat = round(preset["lat"] + (distance * 0.015), 6)
            lon = round(preset["lon"] - (distance * 0.015), 6)

            listings.append(
                Property(
                    id=f"demo-{row.get('rownames')}",
                    address=f"{100 + ((idx + 1) * 7) % 680} {preset['street']}",
                    city=preset["city"],
                    state=preset["state"],
                    zipcode=preset["zipcode"],
                    lat=lat,
                    lon=lon,
                    price=price,
                    beds=beds,
                    baths=baths,
                    area_sqft=area_sqft,
                    year_built=year_built,
                )
            )
        except Exception:
            continue

    LAST_SEARCH_DEBUG.update({
        "endpoint": FALLBACK_LISTINGS_URL,
        "params": {"mode": "fallback"},
        "status": "cached_csv",
        "error": None,
    })
    return listings


def _search_listings_open_dataset(city: str, state: str, max_results: int) -> List[Property]:
    dataset = _load_fallback_dataset()
    if not dataset:
        return []

    city_lower = (city or "").lower()
    state_upper = (state or "").upper()
    filtered = [
        listing for listing in dataset
        if (not state_upper or listing.state.upper() == state_upper)
        and (not city_lower or listing.city.lower() == city_lower)
    ]
    return filtered[:max_results]


def search_listings(city: str, state: str, max_results: int = 50) -> List[Property]:
    # Prefer RapidAPI Zillow if configured
    results = _search_listings_zillow_via_rapidapi(city, state, max_results)
    if results:
        return results
    # Fallback to open dataset so the UI stays populated
    return _search_listings_open_dataset(city, state, max_results)


def get_last_search_debug() -> Dict[str, Any]:
    return LAST_SEARCH_DEBUG.copy()


def fetch_by_zpid(zpid: str) -> Optional[Property]:
    if not RAPIDAPI_KEY:
        # Allow demo lookups by id (demo-###) when running without RapidAPI
        return _get_demo_listing_by_id(zpid)
    base = f"https://{RAPIDAPI_HOST}"
    url = f"{base}/custom_ag/byzpid"
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": RAPIDAPI_HOST,
    }
    params = {"zpid": zpid}
    try:
        response = requests.get(url, headers=headers, params=params, timeout=20)
        response.raise_for_status()
        item: Dict[str, Any] = response.json()
    except Exception:
        return None

    try:
        return Property(
            id=str(item.get("zpid") or zpid),
            address=(
                item.get("address")
                or item.get("streetAddress")
                or (item.get("PropertyAddress", {}).get("streetAddress") if isinstance(item.get("PropertyAddress"), dict) else "")
                or ""
            ),
            city=(
                item.get("city")
                or (item.get("PropertyAddress", {}).get("city") if isinstance(item.get("PropertyAddress"), dict) else "")
                or ""
            ),
            state=(
                item.get("state")
                or (item.get("PropertyAddress", {}).get("state") if isinstance(item.get("PropertyAddress"), dict) else "")
                or ""
            ),
            zipcode=str(
                item.get("zipcode")
                or item.get("zipCode")
                or (item.get("PropertyAddress", {}).get("zipcode") if isinstance(item.get("PropertyAddress"), dict) else "")
                or ""
            ),
            lat=float(item.get("latitude") or item.get("lat") or 0.0),
            lon=float(item.get("longitude") or item.get("lng") or 0.0),
            price=float(
                item.get("price")
                or item.get("unformattedPrice")
                or item.get("Price")
                or item.get("zestimate")
                or 0.0
            ),
            beds=int(item.get("bedrooms") or item.get("Bedrooms") or item.get("beds") or 0),
            baths=float(item.get("bathrooms") or item.get("Bathrooms") or item.get("baths") or 0.0),
            area_sqft=int(item.get("livingArea") or item.get("Area(sqft)") or item.get("area") or 0),
            year_built=(
                int(item.get("yearBuilt")) if str(item.get("yearBuilt") or "").isdigit() else None
            ),
        )
    except Exception:
        return None


def fetch_by_zpids(zpids: List[str]) -> List[Property]:
    results: List[Property] = []
    for z in zpids:
        z = (z or "").strip()
        if not z:
            continue
        p = fetch_by_zpid(z)
        if p is not None:
            results.append(p)
    return results


def _get_demo_listing_by_id(identifier: str) -> Optional[Property]:
    identifier = (identifier or "").strip()
    if not identifier:
        return None
    for listing in _load_fallback_dataset():
        if listing.id.lower() == identifier.lower():
            return listing
    return None
