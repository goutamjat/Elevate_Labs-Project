import streamlit as st
from predict import predict_future_prices, fetch_company_info
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import calendar

st.set_page_config(page_title="Stock Price Future Prediction", layout="centered", page_icon="📈")

# --- Custom CSS for modern look ---
st.markdown('''
    <style>
    .main-card {
        background: #fff;
        border-radius: 18px;
        box-shadow: 0 4px 24px rgba(0,0,0,0.08);
        padding: 2.5rem 2rem 2rem 2rem;
        margin-top: 2rem;
    }
    .company-logo {
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.07);
        margin-bottom: 1rem;
    }
    .pred-table th, .pred-table td {
        padding: 0.5rem 1rem;
        text-align: center;
    }
    .stDataFrame {background: #f8fafc; border-radius: 10px;}
    </style>
''', unsafe_allow_html=True)

# --- Sidebar ---
st.sidebar.title("About")
st.sidebar.info(
    """
    This app predicts future stock closing prices using a deep learning model.\n
    - Enter a stock ticker (e.g., AAPL, MSFT, TSLA)
    - Select how many days to predict
    - See company info, historical chart, and animated predictions!
    \n
    [GitHub Repo](https://github.com/)  
    Made with ❤️ using Streamlit
    """
)

st.title("📈 Stock Price Future Prediction")

with st.form("prediction_form"):
    ticker = st.text_input("Stock Ticker", "AAPL", help="Enter a valid stock symbol, e.g., AAPL, MSFT, TSLA")
    days = st.slider("Days to Predict", 1, 30, 5)
    submitted = st.form_submit_button("Predict")

if submitted:
    with st.spinner("Fetching data and predicting future prices..."):
        try:
            company = fetch_company_info(ticker.upper())
            prices = predict_future_prices(ticker.upper(), days)
            # Historical chart
            df_hist = yf.download(ticker.upper(), period="1y", auto_adjust=True)
            st.markdown('<div class="main-card">', unsafe_allow_html=True)
            st.subheader(f"{company['name']} ({ticker.upper()})")
            if company['logo_url']:
                st.image(company['logo_url'], width=100, use_column_width=False, output_format="auto", caption=" ", channels="RGB")
            if company['longBusinessSummary']:
                st.caption(company['longBusinessSummary'])
            st.write("### Historical Closing Prices (1 year)")
            if not df_hist.empty:
                st.line_chart(df_hist['Close'], use_container_width=True)
            # --- Animated prediction table ---
            st.write(f"### Predicted Next {days} Day(s) Closing Prices:")
            today = datetime.now()
            pred_dates = [today + timedelta(days=i+1) for i in range(days)]
            pred_days = [calendar.day_name[d.weekday()] for d in pred_dates]
            pred_df = pd.DataFrame({
                'Date': [d.strftime('%Y-%m-%d') for d in pred_dates],
                'Day': pred_days,
                'Predicted Price': [f"${p:,.2f}" for p in prices]
            })
            st.dataframe(pred_df, hide_index=True, use_container_width=True)
            # --- Animated chart ---
            st.line_chart(pd.Series(prices, index=[d.strftime('%Y-%m-%d') for d in pred_dates]), use_container_width=True)
            st.success("Prediction complete!")
            st.balloons()
            st.markdown('</div>', unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Prediction failed: {e}")