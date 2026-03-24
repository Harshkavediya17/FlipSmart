import streamlit as st

st.set_page_config(page_title='FlipSmart  Core Workflow', page_icon='', layout='wide')
st.title('Core Algorithm Workflow')

st.subheader('Step 1: Data Acquisition')
st.markdown('- **Sources**: Kaggle datasets, Zillow APIs, OpenStreetMap (neighborhood/amenities)')
st.markdown('- **Attributes**: location, square footage, beds/baths, year built, amenities, listing/sold prices, neighborhood characteristics')

st.subheader('Step 2: Data Cleaning & Feature Engineering')
st.markdown('- **Normalization**: handle missing values, normalize numerics, standardize formats')
st.markdown('- **Derived Features**: `price_per_sqft`, `age`, `renovation_index`, `distance_to_city_center`, `local_avg_price` (neighborhood median)')
st.markdown('- **Quality Validation**: outlier detection and cross-validation')

st.subheader('Step 3: Machine Learning Model Architecture')
st.markdown('- **Fair Price Estimation**: Ensemble (Linear Regression, Random Forest, XGBoost)')
st.markdown('- **Flip Profit Estimator**: historical improvement multipliers and cost models (1020% of property value)')
st.markdown('- **Bid Recommendation System**: ROI bands: >20% Strong Buy, 1020% Moderate Buy, <10% Avoid')
