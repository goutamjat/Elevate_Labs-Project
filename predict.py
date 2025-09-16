# predict.py
import numpy as np
import joblib
import yfinance as yf
from tensorflow.keras.models import load_model
import pandas as pd

# Load model and scaler once
model = load_model("stock_predictor.h5")
scaler = joblib.load("scaler.gz")
TIME_STEP = 100

def fetch_close_prices(ticker):
    try:
        df = yf.download(ticker, period="max", auto_adjust=True)
        if df is None or df.empty or 'Close' not in df:
            raise ValueError("No data found for ticker.")
        return df[['Close']]
    except Exception as e:
        raise ValueError(f"Failed to fetch data for ticker '{ticker}': {e}")

def fetch_company_info(ticker):
    try:
        info = yf.Ticker(ticker).info
        return {
            'name': info.get('shortName', ticker),
            'logo_url': info.get('logo_url', None),
            'longBusinessSummary': info.get('longBusinessSummary', ''),
            'currency': info.get('currency', 'USD')
        }
    except Exception:
        return {'name': ticker, 'logo_url': None, 'longBusinessSummary': '', 'currency': 'USD'}

def predict_future_prices(ticker, num_days):
    df_close = fetch_close_prices(ticker)
    if len(df_close) < TIME_STEP:
        raise ValueError(f"Not enough data to make prediction (need at least {TIME_STEP} days of data).")
    try:
        data = scaler.transform(df_close.values)
    except Exception as e:
        raise ValueError(f"Scaler error: {e}")
    last_data = data[-TIME_STEP:]
    temp_input = list(last_data.reshape(-1))
    output_list = []
    for _ in range(num_days):
        x_input = np.array(temp_input[-TIME_STEP:]).reshape(1, TIME_STEP, 1)
        yhat = model.predict(x_input, verbose=0)
        temp_input.append(yhat[0][0])
        output_list.append(yhat[0][0])
    try:
        future_prices = scaler.inverse_transform(np.array(output_list).reshape(-1, 1)).flatten()
    except Exception as e:
        raise ValueError(f"Scaler inverse error: {e}")
    return future_prices

# --- Example Usage ---
if __name__ == '__main__':
    predicted_aapl_price = predict_next_day('AAPL')
    print(f"Predicted next day's closing price for AAPL: ${predicted_aapl_price:.2f}")

    predicted_msft_price = predict_next_day('MSFT')
    print(f"Predicted next day's closing price for MSFT: ${predicted_msft_price:.2f}")