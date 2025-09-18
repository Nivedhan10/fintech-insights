from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

DB_URL = os.getenv("DATABASE_URL")  # Now this will not be None
engine = create_engine(DB_URL)

def init_db():
    with engine.begin() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS market_data (
            id SERIAL PRIMARY KEY,
            coin VARCHAR(50),
            price_usd FLOAT,
            market_cap FLOAT,
            volume FLOAT,
            date DATE DEFAULT CURRENT_DATE
        )
        """))
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS daily_recommendations (
            id SERIAL PRIMARY KEY,
            date DATE DEFAULT CURRENT_DATE,
            summary TEXT,
            recommendations TEXT
        )
        """))
