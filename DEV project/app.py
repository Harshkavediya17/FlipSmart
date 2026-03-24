import streamlit as st
import pandas as pd
from services import data_sources
from services.prediction import compute_roi, recommend_bid, classify_verdict, estimate_fair_prices
from dotenv import load_dotenv
import os
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(
    page_title='FlipSmart – AI-Powered Real Estate Intelligence',
    page_icon='💡',
    layout='wide'
)

load_dotenv()

st.image('assets/logo.svg', use_column_width=False)
# Inject custom CSS
try:
    with open('assets/theme.css', 'r', encoding='utf-8') as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except Exception:
    pass

MARKETS = {
    'CA': ['San Francisco', 'San Diego'],
    'TX': ['Austin', 'Dallas'],
    'FL': ['Miami', 'Orlando'],
    'NY': ['New York', 'Rochester'],
    'AZ': ['Phoenix', 'Scottsdale'],
}

states = list(MARKETS.keys())



tabs = st.tabs(["Main Dashboard", "DEV AAT"])

with tabs[0]:
    st.markdown(
        """
        <div class="glass-hero">
            <p class="hero-kicker">Liquid Glass Command Center</p>
            <h1>FlipSmart Intelligence Deck</h1>
            <p class="hero-body">
                Apple-inspired translucency meets explainable property analytics.
                Track live comps, fair values, and AI-backed bids inside a luminous cockpit.
            </p>
            <div class="hero-pills">
                <span>Live Listings</span>
                <span>Explainable ROI</span>
                <span>Curated Scenarios</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.title('FlipSmart: AI-Powered Real Estate Investment Intelligence')
    st.write('Transform property investment decisions with ML-driven price analysis, flip forecasting, and intelligent bidding recommendations.')

    with st.sidebar:
        st.header('Search Market')
        state = st.selectbox('State', states, index=states.index('TX'), key='sidebar_state')
        city = st.selectbox('City', MARKETS.get(state, ['Austin']), key='sidebar_city')
        st.divider()
        st.header('Lookup by ZPID')
        zpid = st.text_input('Zillow / Demo ID', placeholder='demo-120', key='sidebar_zpid')
        lookup = st.button('Fetch by ZPID', key='sidebar_lookup')
        with st.expander('Load by multiple IDs'):
            zpid_text = st.text_area('Enter one ID per line (demo-### or Zillow ZPID)', key='sidebar_zpid_text')
            lookup_many = st.button('Fetch ZPIDs', key='sidebar_lookup_many')
        st.caption('Add RAPIDAPI + Zillow keys for live data. Without keys, demo IDs populate the glass. ')

    col1, col2 = st.columns([2, 1])
    with col1:
        st.subheader('Live Listings')
        listings = data_sources.search_listings(city, state, max_results=50)
        if not listings:
            st.error('No live listings returned.')
            dbg = data_sources.get_last_search_debug()
            with st.expander('Debug info'):
                st.write({'host': os.getenv('RAPIDAPI_HOST'), 'endpoint': dbg.get('endpoint'), 'params': dbg.get('params'), 'status': dbg.get('status'), 'error': dbg.get('error')})
        else:
            debug_meta = data_sources.get_last_search_debug()
            if debug_meta.get('status') == 'cached_csv':
                st.info('Streaming from the open Boston housing corpus (Apple glass demo mode). Configure RAPIDAPI keys for live Zillow data.')
            df = pd.DataFrame([vars(p) for p in listings])
            st.dataframe(df, use_container_width=True)

            # Live fair price estimation and recommendations
            fair_prices = estimate_fair_prices(listings)
            if fair_prices:
                df['fair_price'] = fair_prices
                df['renovation_cost'] = (df['price'] * 0.12).round(0)
                df['suggested_bid'] = df.apply(lambda r: recommend_bid(r['fair_price'], r['renovation_cost'], 15.0), axis=1)
                df['predicted_resale'] = (df['fair_price'] * 1.08).round(0)
                df['roi_pct'] = df.apply(lambda r: compute_roi(r['predicted_resale'], r['suggested_bid'], r['renovation_cost']), axis=1)
                df['verdict'] = df['roi_pct'].apply(classify_verdict)

                kpi_col1, kpi_col2, kpi_col3 = st.columns(3)
                with kpi_col1:
                    st.metric('Median Ask', f"${df['price'].median():,.0f}")
                with kpi_col2:
                    st.metric('Median Fair Price', f"${df['fair_price'].median():,.0f}")
                with kpi_col3:
                    st.metric('Avg ROI', f"{df['roi_pct'].mean():.1f}%")

                st.subheader('Live Recommendations')
                st.dataframe(df[['address','city','state','price','fair_price','suggested_bid','predicted_resale','roi_pct','verdict']].head(20), use_container_width=True)

    with col2:
        st.subheader('Quick Calculator')
        fair_price = st.number_input('Fair Price (model)', 250000.0, step=1000.0)
        predicted_resale = st.number_input('Predicted Resale', 300000.0, step=1000.0)
        renovation_cost = st.number_input('Renovation Cost', 30000.0, step=1000.0)
        bid_price = st.number_input('Bid Price', 240000.0, step=1000.0)
        roi = compute_roi(predicted_resale, bid_price, renovation_cost)
        verdict = classify_verdict(roi)
        st.metric('Estimated ROI', f'{roi:.1f}%')
        st.metric('AI Verdict', verdict)
        st.caption('ROI bands: >20% Strong Buy, 10–20% Moderate Buy, <10% Avoid')
        st.divider()
        st.caption('Suggested bid to target 15% ROI:')
        st.code(f"${recommend_bid(fair_price, renovation_cost, 15.0):,.0f}")

    st.divider()
    st.write('Explore full insights from the sidebar: Overview, Objectives, Workflow, Dashboard, Showcase, Scenario.')

    if 'lookup' in locals() and lookup and zpid.strip():
        st.divider()
        st.subheader('ZPID Lookup Result')
        prop = data_sources.fetch_by_zpid(zpid.strip())
        if prop is None:
            st.error('No property found for the provided ZPID or request failed.')
        else:
            dfp = pd.DataFrame([vars(prop)])
            st.dataframe(dfp, use_container_width=True)
            fair = estimate_fair_prices([prop])
            if fair:
                reno = max(10000.0, float(prop.price) * 0.12)
                bid = recommend_bid(fair[0], reno, 15.0)
                resale = fair[0] * 1.08
                roi = compute_roi(resale, bid, reno)
                st.metric('Fair Price (est.)', f"${fair[0]:,.0f}")
                st.metric('Suggested Bid', f"${bid:,.0f}")
                st.metric('Predicted Resale', f"${resale:,.0f}")
                st.metric('Estimated ROI', f"{roi:.1f}%")
                st.metric('Verdict', classify_verdict(roi))

    if 'lookup_many' in locals() and lookup_many and zpid_text.strip():
        zpids = [line.strip() for line in zpid_text.splitlines() if line.strip()]
        props = data_sources.fetch_by_zpids(zpids)
        if props:
            dfm = pd.DataFrame([vars(p) for p in props])
            fair_prices = estimate_fair_prices(props)
            if fair_prices:
                dfm['fair_price'] = fair_prices
                dfm['renovation_cost'] = (dfm['price'] * 0.12).round(0)
                dfm['suggested_bid'] = dfm.apply(lambda r: recommend_bid(r['fair_price'], r['renovation_cost'], 15.0), axis=1)
                dfm['predicted_resale'] = (dfm['fair_price'] * 1.08).round(0)
                dfm['roi_pct'] = dfm.apply(lambda r: compute_roi(r['predicted_resale'], r['suggested_bid'], r['renovation_cost']), axis=1)
                dfm['verdict'] = dfm['roi_pct'].apply(classify_verdict)
            st.subheader('Live Listings (from ZPIDs)')
            st.dataframe(dfm[['address','city','state','price','fair_price','suggested_bid','predicted_resale','roi_pct','verdict']], use_container_width=True)

with tabs[1]:
    st.markdown("""
    <div class="glass-hero">
      <p class="hero-kicker">DEV AAT: Live EDA and Data Insights</p>
      <h1>Exploratory Data Analysis Suite</h1>
      <p class="hero-body">
        A walkthrough of key EDA steps—always using the current live property dataset, fully interactive and glass-themed.
      </p>
    </div>
    """, unsafe_allow_html=True)

    # 1. Define Problem
    with st.expander("1. Define the Problem or Question", expanded=True):
        st.caption("Understand the business or analysis objective. For this live feed: 'What factors drive property prices and ROI?' and 'What patterns emerge in current live US listings?'")

    # 2. Collect, Load and Inspect the Data
    with st.expander("2. Collect & Inspect Data", expanded=True):
        dev_state = st.selectbox('DEV AAT State', states, index=states.index('TX'), key='dev_aat_state')
        dev_city = st.selectbox('DEV AAT City', MARKETS.get(dev_state, ['Austin']), key='dev_aat_city')
        dev_listings = data_sources.search_listings(dev_city, dev_state, max_results=100)
        dev_df = pd.DataFrame([vars(p) for p in dev_listings])
        st.write(f"**Sample data snippet:**")
        st.dataframe(dev_df.head(10), use_container_width=True)
        st.write('**Columns:**', list(dev_df.columns))
        desc = dev_df.describe(include='all').T
        st.dataframe(desc, use_container_width=True)

    # 3. Handle Missing Values/Clean/Explore Distribution
    with st.expander("3. Clean and Diagnose Data", expanded=True):
        st.write("**Missing values per column:**")
        st.dataframe(dev_df.isnull().sum().to_frame("MissingCount"))
        st.write('**Quick Outlier Detection (Z-score):**')
        for col in ['price', 'area_sqft', 'beds', 'baths']:
            try:
                dev_df[f'z_{col}'] = (dev_df[col] - dev_df[col].mean())/dev_df[col].std()
                st.write(f"- {col}: {(abs(dev_df[f'z_{col}']) > 3).sum()} outliers")
            except Exception:
                continue
        st.write('**Distributions:**')
        fig, axs = plt.subplots(1, 4, figsize=(16,3))
        for i, col in enumerate(['price','area_sqft','beds','baths']):
            sns.histplot(dev_df[col].dropna(), kde=True, ax=axs[i], color='skyblue')
            axs[i].set_title(col)
        st.pyplot(fig)

    # 4. Univariate/Bivariate/Multivariate Analysis
    with st.expander("4. Analyze Variables & Relationships", expanded=True):
        st.write('**Univariate (Histograms, KDE):**')
        for col in ['price','area_sqft','beds','baths']:
            st.bar_chart(dev_df[col])
        st.write('**Bivariate (Scatter, Correlation):**')
        st.write('Scatterplot: Price vs Area')
        st.scatter_chart(dev_df[['area_sqft','price']].dropna())
        st.write('Correlation Matrix:')
        corr = dev_df.select_dtypes(include=np.number).corr()
        st.dataframe(corr)
        fig2, ax2 = plt.subplots(figsize=(6,5))
        sns.heatmap(corr, annot=True, fmt=".2f", cmap='Blues', ax=ax2)
        st.pyplot(fig2)
        st.write('**Multivariate: Pairplot**')
        fig3 = sns.pairplot(dev_df[['price','area_sqft','beds','baths']].dropna())
        st.pyplot(fig3)

    # 5. Feature Engineering, Visualization, Dashboard, Summary, Docs, Iteration
    with st.expander("5. Feature Engineering, Dashboards & Insights", expanded=True):
        st.write('**Feature: Price per Sqft**')
        dev_df['price_per_sqft'] = dev_df['price'] / dev_df['area_sqft']
        st.line_chart(dev_df[['price_per_sqft']].dropna())
        st.write('**Feature: ROI Bands**')
        if 'predicted_resale' not in dev_df.columns:
            dev_df['predicted_resale'] = dev_df['price'] * 1.08
            dev_df['renovation_cost'] = dev_df['price'] * 0.12
            dev_df['suggested_bid'] = dev_df['predicted_resale'] / 1.15 - dev_df['renovation_cost']
            dev_df['roi'] = 100 * (dev_df['predicted_resale'] - (dev_df['suggested_bid'] + dev_df['renovation_cost'])) / (dev_df['suggested_bid'] + dev_df['renovation_cost'])
        st.bar_chart(dev_df['roi'])
        st.write('**Visual Dashboards**:')
        st.metric('Median Price', f"${dev_df['price'].median():,.0f}")
        st.metric('Average Area', f"{dev_df['area_sqft'].mean():,.0f} sqft")
        st.metric('Avg Price/Sqft', f"${dev_df['price_per_sqft'].mean():.0f}")
        st.metric('Typical ROI', f"{dev_df['roi'].mean():.1f}%")
        st.caption('Charts and features update on every run. Try changing cities/states above!')
        st.write('**Summary and Documentation:**')
        st.markdown('''
- Patterns: Median housing price, dominant bed/bath configurations, price/sqft trends, and outlier notes are live.
- Iterative Process: Re-run, try different cities, and experiment with feature logic for rapid exploratory analysis—all with Liquid Glass aesthetics.
- All code/statistics/visuals use live-indexed listing data, reproducible for any city/state in the sidebar at left.
        ''')
