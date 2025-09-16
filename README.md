# Stock Price Future Prediction App

This app predicts future stock closing prices using a trained LSTM model. It features a modern Streamlit interface with company info, historical charts, and robust error handling.

## Features

- Predict future closing prices for any stock ticker (default: AAPL)
- Modern, user-friendly Streamlit UI
- Company info, logo, and business summary
- Historical price chart (1 year)
- Table and chart of predicted prices
- Robust error handling for invalid tickers and data issues

## Requirements

- Python 3.8+
- See `requirements.txt` for dependencies

## Running Locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Ensure `stock_predictor.h5` and `scaler.gz` are present in the project directory.
3. Start the Streamlit app:
   ```bash
   streamlit run streamlit_app.py
   ```
4. Open the provided local URL in your browser.

## Deployment

### Streamlit Cloud

- Push your code to a public GitHub repository.
- Go to [Streamlit Cloud](https://share.streamlit.io/) and connect your repo.
- Set the main file as `streamlit_app.py`.
- Add any required secrets (if needed).

### Vercel (Python)

- Vercel is best for frontend frameworks, but you can deploy Streamlit using [Vercel's Python support](https://vercel.com/docs/concepts/functions/serverless-functions/runtimes/python) or use Streamlit Cloud for easiest deployment.

## Notes

- The model is trained on AAPL data. Predictions for other tickers may be less accurate.
- For best results, retrain the model on your target stock(s).
# StockPredictor
