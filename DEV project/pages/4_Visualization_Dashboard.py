import streamlit as st
import plotly.express as px
import pandas as pd

st.set_page_config(page_title='FlipSmart  Visualization Dashboard', page_icon='', layout='wide')
st.title('Visualization Dashboard: Real-Time Market Intelligence')

left, right = st.columns([2,1])
with left:
    st.subheader('Price Comparison Panel')
    data = pd.DataFrame({'Metric':['Listed','Fair Value','Forecasted Resale'],'Price':[300000, 315000, 360000]})
    fig = px.bar(data, x='Metric', y='Price', color='Metric', text='Price')
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader('AI Recommendation Panel')
    st.metric('Suggested Bid', '$288,000')
    st.metric('Expected ROI', '15.2%')
    st.metric('Model Confidence', 'High')
    st.caption('Verdict: Moderate Buy  Short-term Flip Potential')

st.subheader('Flip Profit Simulator')
st.caption('Adjust bid, renovation cost, and resale uplift to simulate ROI')
