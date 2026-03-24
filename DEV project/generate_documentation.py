from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_heading_with_style(doc, text, level=1):
    heading = doc.add_heading(text, level=level)
    return heading

def add_code_block(doc, code_text):
    para = doc.add_paragraph()
    para.style = 'No Spacing'
    run = para.add_run(code_text)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(0, 100, 0)

doc = Document()

# Title Page
title = doc.add_heading('FlipSmart: AI-Powered Real Estate Investment Intelligence Platform', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph('Comprehensive Technical Documentation')
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle_format = subtitle.runs[0] if subtitle.runs else subtitle.add_run('Comprehensive Technical Documentation')
subtitle_format.font.size = Pt(14)
subtitle_format.font.italic = True

doc.add_paragraph()
doc.add_paragraph('Version 1.0')
doc.add_paragraph('Date: November 2025')
doc.add_page_break()

# Table of Contents
doc.add_heading('Table of Contents', 1)
toc_items = [
    '1. Executive Summary',
    '2. System Architecture Overview',
    '3. Frontend Implementation',
    '4. Backend Architecture',
    '5. API Integration and Data Sources',
    '6. Investment Value Calculation Algorithms',
    '7. Machine Learning Models',
    '8. Data Flow and Processing Pipeline',
    '9. User Interface Components',
    '10. Technical Specifications',
    '11. Deployment and Configuration',
    '12. Conclusion and Future Enhancements'
]

for item in toc_items:
    doc.add_paragraph(item, style='List Number')
doc.add_page_break()

# 1. Executive Summary
doc.add_heading('1. Executive Summary', 1)
doc.add_paragraph(
    'FlipSmart is an AI-powered real estate investment intelligence platform that provides real-time property analysis, '
    'machine learning-driven price predictions, flip forecasting, and intelligent bidding recommendations. The platform '
    'combines modern web technologies with advanced data science techniques to help investors make informed property '
    'investment decisions.'
)
doc.add_paragraph(
    'The system features a dual-tab interface: a Main Dashboard for property analysis and investment recommendations, '
    'and a DEV AAT (Exploratory Data Analysis) suite for comprehensive data insights. The platform integrates with live '
    'real estate APIs (Zillow via RapidAPI) and includes a robust fallback mechanism using open datasets to ensure '
    'continuous functionality.'
)

# 2. System Architecture Overview
doc.add_heading('2. System Architecture Overview', 1)
doc.add_heading('2.1 High-Level Architecture', 2)
doc.add_paragraph(
    'FlipSmart follows a client-server architecture built on Streamlit, a Python-based web framework. The architecture '
    'consists of three main layers:'
)
doc.add_paragraph('• Presentation Layer: Streamlit-based web interface with custom CSS styling', style='List Bullet')
doc.add_paragraph('• Business Logic Layer: Python services for data processing and ML predictions', style='List Bullet')
doc.add_paragraph('• Data Layer: API integrations and fallback datasets', style='List Bullet')

doc.add_heading('2.2 Technology Stack', 2)
tech_stack = doc.add_table(rows=1, cols=2)
tech_stack.style = 'Light Grid Accent 1'
header_cells = tech_stack.rows[0].cells
header_cells[0].text = 'Component'
header_cells[1].text = 'Technology'
tech_data = [
    ('Frontend Framework', 'Streamlit 1.37.1'),
    ('Programming Language', 'Python 3.12'),
    ('Data Processing', 'Pandas 2.2.2, NumPy 1.26.4'),
    ('Machine Learning', 'Scikit-learn 1.5.1, XGBoost 2.1.1'),
    ('Data Visualization', 'Matplotlib, Seaborn, Plotly 5.24.0'),
    ('API Integration', 'Requests 2.32.3'),
    ('Styling', 'Custom CSS (Glassmorphism)'),
    ('Environment Management', 'python-dotenv 1.0.1')
]
for component, tech in tech_data:
    row_cells = tech_stack.add_row().cells
    row_cells[0].text = component
    row_cells[1].text = tech

# 3. Frontend Implementation
doc.add_heading('3. Frontend Implementation', 1)
doc.add_heading('3.1 User Interface Design', 2)
doc.add_paragraph(
    'The frontend implements Apple-inspired Liquid Glass design aesthetics using glassmorphism principles. The interface '
    'features translucent surfaces, backdrop blur effects, radial gradients, and smooth animations to create a modern, '
    'premium user experience.'
)

doc.add_heading('3.2 Key UI Components', 2)
doc.add_paragraph('3.2.1 Main Dashboard Tab', style='List Bullet')
doc.add_paragraph(
    'The Main Dashboard provides the core property analysis functionality:'
)
components = [
    'Sidebar Navigation: State and city selection dropdowns, ZPID lookup interface',
    'Live Listings Display: Real-time property data in interactive dataframes',
    'KPI Metrics: Median ask price, fair price estimates, and average ROI',
    'Investment Recommendations: AI-generated bid suggestions with ROI classifications',
    'Quick Calculator: Manual ROI calculation tool for custom scenarios'
]
for comp in components:
    doc.add_paragraph(comp, style='List Bullet 2')

doc.add_paragraph('3.2.2 DEV AAT Tab', style='List Bullet')
doc.add_paragraph(
    'The DEV AAT (Exploratory Data Analysis) tab provides comprehensive data analysis capabilities:'
)
eda_features = [
    'Problem Definition: Clear articulation of analysis objectives',
    'Data Collection & Inspection: Live data loading with descriptive statistics',
    'Data Cleaning: Missing value detection, outlier identification using Z-scores',
    'Univariate Analysis: Distribution visualizations (histograms, KDE plots)',
    'Bivariate Analysis: Scatter plots and correlation matrices',
    'Multivariate Analysis: Pair plots for multi-variable relationships',
    'Feature Engineering: Price per square foot, ROI bands, predicted resale values',
    'Interactive Dashboards: Real-time metrics and visualizations'
]
for feat in eda_features:
    doc.add_paragraph(feat, style='List Bullet 2')

doc.add_heading('3.3 CSS Styling Architecture', 2)
doc.add_paragraph(
    'The frontend styling is defined in assets/theme.css and implements the following design principles:'
)
styling_points = [
    'CSS Variables: Centralized color scheme and design tokens',
    'Radial Gradients: Multi-layer background effects with blur filters',
    'Backdrop Filters: blur(25px) for glass-like translucency',
    'Box Shadows: Layered shadows for depth and elevation',
    'Transitions: Smooth animations on hover and interaction',
    'Responsive Design: Clamp functions for fluid typography'
]
for point in styling_points:
    doc.add_paragraph(point, style='List Bullet')

add_code_block(doc, '''
:root {
  --glass-surface: rgba(255, 255, 255, 0.08);
  --glass-border: rgba(255, 255, 255, 0.18);
  --text: #f5f7ff;
  --accent: #9ce6ff;
}

.glass-hero {
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.16), rgba(18, 24, 41, 0.65));
  border: 1px solid rgba(255, 255, 255, 0.35);
  backdrop-filter: blur(25px);
  box-shadow: 0 30px 90px rgba(8, 15, 40, 0.45);
}
''')

# 4. Backend Architecture
doc.add_heading('4. Backend Architecture', 1)
doc.add_heading('4.1 Service Layer Structure', 2)
doc.add_paragraph(
    'The backend is organized into modular services for maintainability and separation of concerns:'
)

doc.add_paragraph('4.1.1 Data Sources Service (services/data_sources.py)', style='List Bullet')
doc.add_paragraph(
    'Handles all data acquisition and normalization:'
)
data_service_features = [
    'Property dataclass definition for structured data representation',
    'RapidAPI/Zillow integration with multiple endpoint fallback strategies',
    'Open dataset fallback mechanism using Boston housing corpus',
    'Data transformation and geographic distribution across preset markets',
    'ZPID-based property lookup (both live and demo modes)',
    'LRU caching for fallback dataset to optimize performance'
]
for feat in data_service_features:
    doc.add_paragraph(feat, style='List Bullet 2')

doc.add_paragraph('4.1.2 Prediction Service (services/prediction.py)', style='List Bullet')
doc.add_paragraph(
    'Contains all machine learning and investment calculation logic:'
)
prediction_features = [
    'Fair price estimation using RandomForestRegressor',
    'ROI calculation algorithms',
    'Bid recommendation engine',
    'Investment verdict classification',
    'Feature extraction from property objects'
]
for feat in prediction_features:
    doc.add_paragraph(feat, style='List Bullet 2')

# 5. API Integration
doc.add_heading('5. API Integration and Data Sources', 1)
doc.add_heading('5.1 Primary API: Zillow via RapidAPI', 2)
doc.add_paragraph(
    'The platform integrates with Zillow real estate data through RapidAPI. The integration includes:'
)
api_details = [
    'Multiple endpoint fallback strategy: 15 different API paths are tried sequentially',
    'Authentication: X-RapidAPI-Key and X-RapidAPI-Host headers',
    'Error handling: Graceful degradation with detailed debug information',
    'Data normalization: Flexible parsing to handle varying API response formats',
    'Timeout management: 20-second timeout for API requests'
]
for detail in api_details:
    doc.add_paragraph(detail, style='List Bullet')

add_code_block(doc, '''
def _search_listings_zillow_via_rapidapi(city: str, state: str, max_results: int):
    base = f"https://{RAPIDAPI_HOST}"
    search_paths = [
        (f"{base}/custom_ag/search_by_location", {"location": loc}),
        # ... 14 additional fallback paths
    ]
    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": RAPIDAPI_HOST,
    }
    # Try each endpoint until successful
''')

doc.add_heading('5.2 Fallback Data Source', 2)
doc.add_paragraph(
    'When API keys are not configured or API calls fail, the system uses an open dataset:'
)
fallback_details = [
    'Source: Boston Housing Dataset from Rdatasets (MASS package)',
    'Transformation: Data is mapped to 10 preset US markets (CA, TX, FL, NY, AZ)',
    'Feature Engineering: Rooms converted to beds/baths, distance to area calculations',
    'Geographic Distribution: Properties distributed across major cities using modulo indexing',
    'Caching: LRU cache with maxsize=1 ensures dataset is loaded once per session'
]
for detail in fallback_details:
    doc.add_paragraph(detail, style='List Bullet')

doc.add_heading('5.3 Data Flow Integration', 2)
doc.add_paragraph(
    'The API integration follows this flow:'
)
flow_steps = [
    '1. User selects state/city in UI',
    '2. search_listings() function called with location parameters',
    '3. Primary attempt: RapidAPI/Zillow endpoint (if keys configured)',
    '4. Fallback: Open dataset filtered by location',
    '5. Data normalized to Property dataclass objects',
    '6. Results passed to prediction service for analysis',
    '7. Processed data displayed in UI with ML predictions'
]
for step in flow_steps:
    doc.add_paragraph(step, style='List Bullet')

# 6. Investment Value Calculation Algorithms
doc.add_heading('6. Investment Value Calculation Algorithms', 1)
doc.add_heading('6.1 Fair Price Estimation Algorithm', 2)
doc.add_paragraph(
    'The fair price estimation uses a two-tier approach:'
)

doc.add_paragraph('6.1.1 Machine Learning Approach (Primary)', style='List Bullet')
doc.add_paragraph(
    'When sufficient data is available (≥30 properties), a RandomForestRegressor model is used:'
)
ml_details = [
    'Model Type: RandomForestRegressor with 200 estimators',
    'Features Extracted: [beds, baths, area_sqft, latitude, longitude]',
    'Target Variable: Property price',
    'Training: Model trained on-the-fly using current listing data',
    'Prediction: Fair prices predicted for all properties in the dataset'
]
for detail in ml_details:
    doc.add_paragraph(detail, style='List Bullet 2')

add_code_block(doc, '''
def estimate_fair_prices(listings: List[object]) -> List[float]:
    X, y = _extract_features(listings)
    if len(y) >= 30 and RandomForestRegressor is not None:
        model = RandomForestRegressor(n_estimators=200, random_state=42)
        model.fit(X, y)
        fair_prices = model.predict(X)
        return fair_prices.tolist()
''')

doc.add_paragraph('6.1.2 Heuristic Fallback Approach', style='List Bullet')
doc.add_paragraph(
    'When insufficient data is available, a price-per-square-foot heuristic is used:'
)
heuristic_formula = doc.add_paragraph()
heuristic_formula.add_run('Formula: Fair Price = Area (sqft) × Median Price per Square Foot')
heuristic_formula.runs[0].font.bold = True
doc.add_paragraph(
    'The median price per square foot is calculated from all valid properties in the dataset, '
    'ensuring a reasonable estimate even with limited data.'
)

doc.add_heading('6.2 ROI Calculation Algorithm', 2)
doc.add_paragraph(
    'Return on Investment (ROI) is calculated using the following formula:'
)
roi_formula = doc.add_paragraph()
roi_formula.add_run('ROI% = [(Predicted Resale - (Bid Price + Renovation Cost)) / (Bid Price + Renovation Cost)] × 100')
roi_formula.runs[0].font.bold = True

add_code_block(doc, '''
def compute_roi(predicted_resale: float, bid_price: float, renovation_cost: float) -> float:
    profit = predicted_resale - (bid_price + renovation_cost)
    if bid_price + renovation_cost <= 0:
        return 0.0
    return 100.0 * profit / (bid_price + renovation_cost)
''')

doc.add_paragraph('Key Components:')
roi_components = [
    'Predicted Resale: Estimated future sale price (typically fair_price × 1.08)',
    'Bid Price: Proposed purchase price',
    'Renovation Cost: Estimated improvement expenses (typically 12% of current price)',
    'Total Investment: Sum of bid price and renovation cost'
]
for comp in roi_components:
    doc.add_paragraph(comp, style='List Bullet')

doc.add_heading('6.3 Bid Recommendation Algorithm', 2)
doc.add_paragraph(
    'The system recommends optimal bid prices to achieve a target ROI (default 15%):'
)
bid_formula = doc.add_paragraph()
bid_formula.add_run('Recommended Bid = [Fair Price / (1 + Target ROI%)] - Renovation Cost')
bid_formula.runs[0].font.bold = True

doc.add_paragraph('Mathematical Derivation:')
derivation = [
    'Let C = Bid Price + Renovation Cost',
    'ROI% = (Fair Price - C) / C × 100',
    'Solving for C: C = Fair Price / (1 + ROI/100)',
    'Therefore: Bid Price = C - Renovation Cost'
]
for step in derivation:
    doc.add_paragraph(step, style='List Bullet')

add_code_block(doc, '''
def recommend_bid(fair_price: float, renovation_cost: float, target_roi: float = 15.0) -> float:
    C = fair_price / (1.0 + target_roi / 100.0)
    return max(0.0, C - renovation_cost)
''')

doc.add_heading('6.4 Investment Verdict Classification', 2)
doc.add_paragraph(
    'Properties are classified into investment categories based on calculated ROI:'
)
verdict_table = doc.add_table(rows=4, cols=2)
verdict_table.style = 'Light Grid Accent 1'
header = verdict_table.rows[0].cells
header[0].text = 'ROI Range'
header[1].text = 'Verdict'
verdict_data = [
    ('> 20%', 'Strong Buy'),
    ('10% - 20%', 'Moderate Buy'),
    ('< 10%', 'Avoid')
]
for roi_range, verdict in verdict_data:
    row = verdict_table.add_row().cells
    row[0].text = roi_range
    row[1].text = verdict

# 7. Machine Learning Models
doc.add_heading('7. Machine Learning Models', 1)
doc.add_heading('7.1 RandomForestRegressor Configuration', 2)
ml_config = [
    'Algorithm: Random Forest (Ensemble Learning)',
    'Number of Estimators: 200 decision trees',
    'Random State: 42 (for reproducibility)',
    'Features: 5-dimensional feature vector [beds, baths, area_sqft, lat, lon]',
    'Training Mode: Online learning (model retrained on each query with current data)',
    'Advantages: Handles non-linear relationships, feature importance, robust to outliers'
]
for config in ml_config:
    doc.add_paragraph(config, style='List Bullet')

doc.add_heading('7.2 Feature Engineering', 2)
doc.add_paragraph('The model uses the following engineered features:')
features_table = doc.add_table(rows=6, cols=3)
features_table.style = 'Light Grid Accent 1'
feat_header = features_table.rows[0].cells
feat_header[0].text = 'Feature'
feat_header[1].text = 'Type'
feat_header[2].text = 'Description'
feat_data = [
    ('beds', 'Integer', 'Number of bedrooms'),
    ('baths', 'Float', 'Number of bathrooms'),
    ('area_sqft', 'Integer', 'Total square footage'),
    ('lat', 'Float', 'Geographic latitude'),
    ('lon', 'Float', 'Geographic longitude')
]
for feat, ftype, desc in feat_data:
    row = features_table.add_row().cells
    row[0].text = feat
    row[1].text = ftype
    row[2].text = desc

# 8. Data Flow and Processing Pipeline
doc.add_heading('8. Data Flow and Processing Pipeline', 1)
doc.add_paragraph('The complete data processing pipeline:')
pipeline_steps = [
    '1. User Input: State/city selection or ZPID lookup',
    '2. Data Acquisition: API call or fallback dataset query',
    '3. Data Normalization: Raw data converted to Property dataclass objects',
    '4. Feature Extraction: Property attributes extracted for ML model',
    '5. Fair Price Prediction: ML model or heuristic calculates fair values',
    '6. Investment Calculations: ROI, bid recommendations, verdicts computed',
    '7. Data Enrichment: Additional features (price/sqft, renovation costs) added',
    '8. Presentation: Results displayed in interactive UI with visualizations'
]
for step in pipeline_steps:
    doc.add_paragraph(step, style='List Number')

# 9. User Interface Components
doc.add_heading('9. User Interface Components', 1)
doc.add_heading('9.1 Interactive Widgets', 2)
widgets = [
    'Selectbox: State and city selection with unique keys',
    'Text Input: ZPID lookup with placeholder text',
    'Text Area: Multi-ZPID bulk lookup',
    'Buttons: Trigger data fetching and calculations',
    'Number Input: Manual calculator inputs',
    'Dataframes: Interactive property listings display',
    'Metrics: KPI cards with formatted currency/percentages',
    'Charts: Bar, scatter, line, and heatmap visualizations'
]
for widget in widgets:
    doc.add_paragraph(widget, style='List Bullet')

doc.add_heading('9.2 Responsive Layout', 2)
doc.add_paragraph(
    'The interface uses Streamlit\'s column system for responsive design:'
)
layout_info = [
    'Main Content: 2:1 column ratio (listings:calculator)',
    'KPI Metrics: 3-column grid for key statistics',
    'Sidebar: Persistent navigation and search controls',
    'Tabs: Main Dashboard and DEV AAT for feature separation'
]
for info in layout_info:
    doc.add_paragraph(info, style='List Bullet')

# 10. Technical Specifications
doc.add_heading('10. Technical Specifications', 1)
doc.add_heading('10.1 System Requirements', 2)
requirements = [
    'Python: 3.12 or higher',
    'Memory: Minimum 2GB RAM (4GB recommended)',
    'Storage: 500MB for dependencies and datasets',
    'Network: Internet connection for API calls and dataset downloads',
    'Browser: Modern browser with JavaScript enabled (Chrome, Firefox, Edge)'
]
for req in requirements:
    doc.add_paragraph(req, style='List Bullet')

doc.add_heading('10.2 Environment Variables', 2)
doc.add_paragraph('Optional configuration via .env file:')
env_vars = [
    'RAPIDAPI_KEY: API key for Zillow data access',
    'RAPIDAPI_HOST: API host endpoint (default: zillow56.p.rapidapi.com)',
    'ZILLOW_API_KEY: Alternative Zillow API key',
    'FALLBACK_LISTINGS_URL: Custom fallback dataset URL',
    'FALLBACK_PRICE_MULTIPLIER: Price scaling factor (default: 10000)'
]
for var in env_vars:
    doc.add_paragraph(var, style='List Bullet')

doc.add_heading('10.3 Performance Characteristics', 2)
performance = [
    'API Response Time: 1-3 seconds (depending on endpoint)',
    'Fallback Dataset Load: ~2 seconds (cached after first load)',
    'ML Model Training: <1 second for 50-100 properties',
    'UI Rendering: Real-time updates on user interaction',
    'Concurrent Users: Streamlit handles multiple sessions independently'
]
for perf in performance:
    doc.add_paragraph(perf, style='List Bullet')

# 11. Deployment and Configuration
doc.add_heading('11. Deployment and Configuration', 1)
doc.add_heading('11.1 Installation Steps', 2)
install_steps = [
    '1. Clone or download the project repository',
    '2. Create virtual environment: python -m venv venv',
    '3. Activate virtual environment: venv\\Scripts\\activate (Windows)',
    '4. Install dependencies: pip install -r requirements.txt',
    '5. (Optional) Create .env file with API keys',
    '6. Run application: streamlit run app.py'
]
for step in install_steps:
    doc.add_paragraph(step, style='List Number')

doc.add_heading('11.2 Configuration Options', 2)
doc.add_paragraph(
    'The application can be configured for different deployment scenarios:'
)
config_scenarios = [
    'Development Mode: Uses fallback dataset, no API keys required',
    'Production Mode: Configure RAPIDAPI_KEY for live Zillow data',
    'Custom Dataset: Set FALLBACK_LISTINGS_URL to use alternative data source',
    'Port Configuration: streamlit run app.py --server.port 8501'
]
for scenario in config_scenarios:
    doc.add_paragraph(scenario, style='List Bullet')

# 12. Conclusion
doc.add_heading('12. Conclusion and Future Enhancements', 1)
doc.add_paragraph(
    'FlipSmart represents a comprehensive solution for real estate investment analysis, combining modern web technologies '
    'with advanced machine learning techniques. The platform\'s dual-tab interface provides both practical investment '
    'tools and educational data analysis capabilities.'
)
doc.add_paragraph(
    'The system\'s robust architecture, with its API integration and fallback mechanisms, ensures reliable operation '
    'across various deployment scenarios. The liquid glass UI design creates an engaging user experience while maintaining '
    'functional clarity.'
)

doc.add_heading('12.1 Future Enhancement Opportunities', 2)
enhancements = [
    'Advanced ML Models: Integration of XGBoost, neural networks, or ensemble methods',
    'Historical Data Analysis: Time-series forecasting using Prophet',
    'Geographic Visualization: Interactive maps with Folium integration',
    'User Authentication: Multi-user support with saved preferences',
    'Export Functionality: PDF reports, CSV exports of analysis results',
    'Real-time Notifications: Alerts for properties matching investment criteria',
    'Comparative Analysis: Side-by-side property comparison tools',
    'Market Trends: Long-term market analysis and trend predictions'
]
for enhancement in enhancements:
    doc.add_paragraph(enhancement, style='List Bullet')

doc.add_paragraph()
doc.add_paragraph('--- End of Document ---', style='Intense Quote')

# Save document
doc.save('FlipSmart_Technical_Documentation.docx')
print("Documentation generated successfully: FlipSmart_Technical_Documentation.docx")


