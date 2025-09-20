import requests

ALPHA_VANTAGE_KEY = "58859927b35840f8876ff1eb3ac5ea47"

def fetch_earnings(ticker="MSFT"):
    url = f"https://www.alphavantage.co/query?function=EARNINGS&symbol={ticker}&apikey={ALPHA_VANTAGE_KEY}"
    r = requests.get(url).json()
    return r["quarterlyEarnings"][:3]

if __name__ == "__main__":
    earnings = fetch_earnings("AAPL")
    for e in earnings:
        print(f"{e['fiscalDateEnding']} EPS: {e['reportedEPS']} vs {e['estimatedEPS']}")
