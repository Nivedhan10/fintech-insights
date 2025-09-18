from sqlalchemy import text
from db import engine

def test_db():
    with engine.begin() as conn:
        # Insert dummy market data
        conn.execute(text("""
            INSERT INTO market_data (coin, price_usd, market_cap, volume)
            VALUES ('Bitcoin', 45000.50, 850000000000, 35000000000)
        """))

        # Insert dummy recommendation
        conn.execute(text("""
            INSERT INTO daily_recommendations (summary, recommendations)
            VALUES ('Market looking strong today', 'Consider buying BTC and ETH')
        """))

        # Fetch market data
        market_rows = conn.execute(text("SELECT * FROM market_data")).fetchall()
        print("📊 Market Data:", market_rows)

        # Fetch recommendations
        rec_rows = conn.execute(text("SELECT * FROM daily_recommendations")).fetchall()
        print("📝 Recommendations:", rec_rows)

if __name__ == "__main__":
    test_db()
