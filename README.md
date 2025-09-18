# Fintech Insights Pipeline

This project:
1. Fetches daily crypto market data (CoinGecko API).
2. Stores into PostgreSQL (Railway).
3. Analyzes with GPT-4 (LLM).
4. Displays insights via Streamlit UI.

## Tech
- Python (ETL, LLM, UI)
- PostgreSQL (Railway)
- OpenAI GPT-4
- Streamlit (dashboard)

## Setup
```bash
pip install -r requirements.txt
export DATABASE_URL=postgresql://...
export OPENAI_API_KEY=sk-...
python etl.py   # fetch data
python analyze.py  # generate insights
streamlit run ui.py  # dashboard
