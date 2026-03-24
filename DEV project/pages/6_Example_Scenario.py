import streamlit as st

st.set_page_config(page_title='FlipSmart – Example Scenario', page_icon='🏠', layout='wide')
st.title('Example Investment Scenario')

st.subheader('Property Details')
st.markdown('- **Type**: 3BHK, 1,500 sq. ft.')
st.markdown('- **Listed Price**: ₹90,00,000')
st.markdown('- **Area Average**: ₹95,00,000')
st.markdown('- **Model Fair Price**: ₹92,50,000')
st.markdown('- **Renovation Cost**: ₹5,00,000')
st.markdown('- **Predicted Resale**: ₹1,05,00,000')

st.subheader('FlipSmart Analysis')
st.markdown('- **Underpriced**: 2.7%')
st.markdown('- **Estimated ROI**: 9.5%')
st.markdown('- **Verdict**: Moderate Buy – Short-term Flip Potential')
st.markdown('- **Suggested Bid**: ₹88,00,000')
