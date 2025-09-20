from fastapi import FastAPI
from news_pipeline import fetch_news, analyze_news
from earnings_pipeline import fetch_earnings
app = FastAPI()

@app.get("/news/{ticker}")
def news_sentiment(ticker: str):
    articles = fetch_news(ticker)
    analyzed = analyze_news(articles[:5])
    return {"ticker": ticker, "news": analyzed}

@app.get("/earnings/{ticker}")
def earnings_info(ticker: str):
    return {"ticker": ticker, "earnings": fetch_earnings(ticker)}
