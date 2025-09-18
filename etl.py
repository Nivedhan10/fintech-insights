import requests
from sqlalchemy import text
from db import engine, init_db

COINS = ["bitcoin", "ethereum", "solana"]

def fetch_and_store():
    init_db()
    url = f"https://api.coingecko.com/api/v3/coins/markets"
    params = {"vs_currency": "usd", "ids": ",".join(COINS)}
    data = requests.get(url, params=params).json()

    with engine.begin() as conn:
        for coin in data:
            conn.execute(text("""
                INSERT INTO market_data (coin, price_usd, market_cap, volume)
                VALUES (:coin, :price, :cap, :vol)
            """), {
                "coin": coin["id"],
                "price": coin["current_price"],
                "cap": coin["market_cap"],
                "vol": coin["total_volume"]
            })

if __name__ == "__main__":
    fetch_and_store()
