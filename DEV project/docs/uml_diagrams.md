# FlipSmart UML Diagrams

This document contains UML diagrams for the FlipSmart real estate investment intelligence application.

## Diagrams Available

1. **Class Diagram** (`uml_class_diagram.puml`) - Shows data structures and service classes
2. **Component Diagram** (`uml_component_diagram.puml`) - Shows system architecture and component relationships
3. **Sequence Diagram** (`uml_sequence_diagram.puml`) - Shows interaction flows for key use cases

## Viewing the Diagrams

### Option 1: PlantUML (Recommended)
1. Install PlantUML: http://plantuml.com/starting
2. Use VS Code extension: "PlantUML" by jebbs
3. Or use online viewer: http://www.plantuml.com/plantuml/uml/

### Option 2: Mermaid (Alternative)
See the Mermaid versions below for easier viewing in markdown viewers.

---

## Class Diagram (Mermaid)

```mermaid
classDiagram
    class Property {
        +str id
        +str address
        +str city
        +str state
        +str zipcode
        +float lat
        +float lon
        +float price
        +int beds
        +float baths
        +int area_sqft
        +Optional[int] year_built
    }
    
    class PredictionResult {
        +float fair_price
        +float predicted_resale
        +float renovation_cost
        +float roi_pct
        +str verdict
        +float suggested_bid
    }
    
    class DataSources {
        -str ZILLOW_API_KEY
        -str RAPIDAPI_KEY
        -str RAPIDAPI_HOST
        -Dict LAST_SEARCH_DEBUG
        +search_listings(city, state, max_results) List[Property]
        +fetch_by_zpid(zpid) Optional[Property]
        +fetch_by_zpids(zpids) List[Property]
        +get_last_search_debug() Dict
        -_search_listings_zillow_via_rapidapi() List[Property]
    }
    
    class Prediction {
        +compute_roi(predicted_resale, bid_price, renovation_cost) float
        +recommend_bid(fair_price, renovation_cost, target_roi) float
        +classify_verdict(roi_pct) str
        +estimate_fair_prices(listings) List[float]
        -_extract_features(listings) Tuple
    }
    
    class StreamlitApp {
        +main()
        +render_sidebar()
        +render_listings()
        +render_calculator()
        +render_zpid_lookup()
    }
    
    DataSources --> Property : creates
    Prediction --> Property : uses
    Prediction --> PredictionResult : creates
    StreamlitApp --> DataSources : uses
    StreamlitApp --> Prediction : uses
```

## Component Diagram (Mermaid)

```mermaid
graph TB
    subgraph "FlipSmart Application"
        UI[Streamlit UI]
        MainPage[Main Page]
        Overview[Overview Page]
        Objectives[Objectives Page]
        Workflow[Workflow Page]
        Dashboard[Dashboard Page]
        Showcase[Showcase Page]
        Scenario[Scenario Page]
        
        DataService[Data Sources Service]
        PredictionService[Prediction Service]
        
        PropertyModel[Property Model]
        PredictionModel[PredictionResult Model]
    end
    
    subgraph "External Services"
        ZillowAPI[Zillow API via RapidAPI]
        EnvVars[Environment Variables]
    end
    
    subgraph "ML Models"
        MLModel[RandomForest Regressor]
        Heuristic[Heuristic Fallback]
    end
    
    UI --> MainPage
    UI --> Overview
    UI --> Objectives
    UI --> Workflow
    UI --> Dashboard
    UI --> Showcase
    UI --> Scenario
    
    MainPage --> DataService
    MainPage --> PredictionService
    Overview --> DataService
    Objectives --> DataService
    Workflow --> DataService
    Dashboard --> DataService
    Showcase --> DataService
    Scenario --> DataService
    
    DataService --> PropertyModel
    PredictionService --> PredictionModel
    DataService --> ZillowAPI
    DataService --> EnvVars
    PredictionService --> MLModel
    PredictionService --> Heuristic
```

## Sequence Diagram (Mermaid)

```mermaid
sequenceDiagram
    participant User
    participant UI as Streamlit UI
    participant DataService as Data Sources Service
    participant PredictionService as Prediction Service
    participant ZillowAPI as Zillow API
    participant MLModel as ML Model

    Note over User,MLModel: Property Search Flow
    
    User->>UI: Select city/state
    UI->>DataService: search_listings(city, state)
    DataService->>ZillowAPI: GET /search_by_location
    ZillowAPI-->>DataService: JSON response
    DataService->>DataService: Parse & normalize
    DataService-->>UI: List[Property]
    UI->>PredictionService: estimate_fair_prices(listings)
    
    alt Sufficient data (>=30)
        PredictionService->>MLModel: Train RandomForest
        MLModel-->>PredictionService: Trained model
        PredictionService->>MLModel: Predict prices
        MLModel-->>PredictionService: fair_prices
    else Insufficient data
        PredictionService->>PredictionService: Use heuristic
    end
    
    PredictionService-->>UI: List[float] fair_prices
    UI->>UI: Calculate metrics
    UI->>PredictionService: compute_roi(...)
    UI->>PredictionService: classify_verdict(roi)
    PredictionService-->>UI: verdict
    UI-->>User: Display recommendations
```

---

## System Overview

**FlipSmart** is a Streamlit-based application that provides AI-powered real estate investment intelligence. The system:

- **Fetches property data** from Zillow via RapidAPI
- **Estimates fair prices** using ML models (RandomForest) or heuristics
- **Calculates ROI** and provides investment recommendations
- **Suggests optimal bids** based on target ROI thresholds
- **Classifies properties** as "Strong Buy", "Moderate Buy", or "Avoid"

### Key Components

1. **Data Sources Service**: Handles all external API interactions with Zillow
2. **Prediction Service**: Contains ML models and business logic for price estimation and ROI calculations
3. **Streamlit UI**: Multi-page interface for user interaction
4. **Data Models**: Property and PredictionResult dataclasses for structured data handling


