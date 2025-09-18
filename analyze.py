import os
from sqlalchemy import text
from db import engine, init_db
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_latest():
    init_db()
    with engine.begin() as conn:
        rows = conn.execute(text("""
            SELECT coin, price_usd, market_cap, volume, date
            FROM market_data
            WHERE date = CURRENT_DATE
        """)).mappings().all()

    if not rows:
        return "No data available."

    formatted = "\n".join([
        f"{r['coin']}: Price={r['price_usd']}, Cap={r['market_cap']}, Volume={r['volume']}"
        for r in rows
    ])

    prompt = f"""
    You are a fintech analyst. Based on the following market data for today, provide:
    1. A short performance summary.
    2. Three actionable recommendations.

    Data:
    {formatted}
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        output = response.choices[0].message.content
    except Exception as e:
        print("⚠️ OpenAI quota error or API issue. Using mock recommendations.")
        output = """Summary: Market appears stable with moderate trading activity.
Recommendations:
1. Monitor BTC price closely for breakout signals.
2. Diversify holdings by allocating to ETH and SOL.
3. Consider setting stop-loss orders to manage downside risk.
"""

    # Save to DB
    with engine.begin() as conn:
        conn.execute(text("""
            INSERT INTO daily_recommendations (summary, recommendations)
            VALUES (:summary, :recs)
        """), {"summary": output, "recs": output})

    print("✅ Analysis completed and saved.")

if __name__ == "__main__":
    analyze_latest()
