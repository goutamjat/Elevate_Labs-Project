# main.py
from fastapi import FastAPI, Query
from predict import predict_future_prices

app = FastAPI(title="Stock Prediction API")

@app.get("/predict/{stock_ticker}")
async def get_prediction(stock_ticker: str, days: int = Query(1, ge=1, le=30)):
    """
    Predict future stock prices for the next `days` days.
    Example: /predict/AAPL?days=5
    """
    try:
        prices = predict_future_prices(stock_ticker.upper(), days)
        return {
            "stock_ticker": stock_ticker.upper(),
            "predicted_prices": [f"{p:.2f}" for p in prices]
        }
    except Exception as e:
        # Log error here if needed
        return {"error": str(e)}