from dataclasses import dataclass
from typing import Optional, List, Tuple
import numpy as np
try:
    from sklearn.ensemble import RandomForestRegressor
except Exception:
    RandomForestRegressor = None  # Guarded import; fallback to heuristics

@dataclass
class PredictionResult:
    fair_price: float
    predicted_resale: float
    renovation_cost: float
    roi_pct: float
    verdict: str
    suggested_bid: float


def compute_roi(predicted_resale: float, bid_price: float, renovation_cost: float) -> float:
    profit = predicted_resale - (bid_price + renovation_cost)
    if bid_price + renovation_cost <= 0:
        return 0.0
    return 100.0 * profit / (bid_price + renovation_cost)


def recommend_bid(fair_price: float, renovation_cost: float, target_roi: float = 15.0) -> float:
    # Simple heuristic: aim for target ROI given fair_price resale assumption
    # Solve for bid in ROI equation where predicted_resale ~ fair_price
    # ROI% = (fair_price - (bid + reno)) / (bid + reno) * 100
    # Let C = bid + reno; ROI/100 = (fair_price - C)/C => C = fair_price / (1 + ROI)
    C = fair_price / (1.0 + target_roi / 100.0)
    return max(0.0, C - renovation_cost)


def classify_verdict(roi_pct: float) -> str:
    if roi_pct > 20.0:
        return 'Strong Buy'
    if 10.0 <= roi_pct <= 20.0:
        return 'Moderate Buy'
    return 'Avoid'


def _extract_features(listings: List[object]) -> Tuple[np.ndarray, np.ndarray]:
    X_list: List[List[float]] = []
    y_list: List[float] = []
    for p in listings:
        try:
            X_list.append([
                float(getattr(p, 'beds', 0) or 0),
                float(getattr(p, 'baths', 0.0) or 0.0),
                float(getattr(p, 'area_sqft', 0) or 0),
                float(getattr(p, 'lat', 0.0) or 0.0),
                float(getattr(p, 'lon', 0.0) or 0.0),
            ])
            y_list.append(float(getattr(p, 'price', 0.0) or 0.0))
        except Exception:
            continue
    return np.array(X_list, dtype=float), np.array(y_list, dtype=float)


def estimate_fair_prices(listings: List[object]) -> List[float]:
    if not listings:
        return []

    X, y = _extract_features(listings)
    if len(y) >= 30 and RandomForestRegressor is not None:
        try:
            model = RandomForestRegressor(n_estimators=200, random_state=42)
            model.fit(X, y)
            fair_prices = model.predict(X)
            return fair_prices.tolist()
        except Exception:
            pass

    # Heuristic fallback: use median price_per_sqft times property area
    with np.errstate(divide='ignore', invalid='ignore'):
        areas = X[:, 2]
        valid = areas > 0
        ppsf = np.where(valid, y / np.maximum(areas, 1.0), np.nan)
        median_ppsf = np.nanmedian(ppsf)
        fair_prices = np.where(valid, areas * median_ppsf, y)
    return fair_prices.tolist()
