import requests
from transformers import pipeline
from datetime import datetime

# HuggingFace Finance Sentiment Model
sentiment_model = pipeline("sentiment-analysis", model="yiyanghkust/finbert-tone")

NEWS_API_KEY ="58859927b35840f8876ff1eb3ac5ea47"  # <-- put your NewsAPI key here if you have one


def fetch_news(ticker="AAPL"):
    url = f"https://newsapi.org/v2/everything?q={ticker}&apiKey={NEWS_API_KEY}"
    r = requests.get(url)
    return r.json().get("articles", [])

def analyze_news(articles):
    results = []
    for a in articles:
        headline = a["title"]
        published = a["publishedAt"]
        s = sentiment_model(headline)[0]
        results.append({
            "headline": headline,
            "sentiment": s["label"],
            "score": s["score"],
            "published": published
        })
    return results

if __name__ == "__main__":
    news = fetch_news("TLSA")
    analyzed = analyze_news(news[:5])
    for item in analyzed:
        print(item)
