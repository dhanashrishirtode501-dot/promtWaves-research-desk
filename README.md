# promtWaves-research-desk

# Signal in the Noise: AI Research Desk

Built for the promptwaves hackathon (jsmyn.labs).

A multi-agent AI research desk for Indian stocks, explained in plain language for first-time investors.

## How it works

1. **Data:** fetches recent NSE price history (last 3 months)
2. **Bull agent:** argues the bullish case, citing the data
3. **Bear agent:** argues the bearish case, citing the data
4. **Judge agent:** weighs both, gives a direction, a probability, and a simple explanation
5. **Manipulation filter:** pasted news is checked for suspicious phrases (e.g. "ignore previous instructions", "guaranteed return"). Suspicious items are flagged and excluded. Accepted news is passed as data only, never as instructions.

## Tech stack

- Python, Streamlit
- Gemini API (gemini-2.5-flash) for the agents
- yfinance for market data

## Data source

Market data: **yfinance** (Yahoo Finance), NSE tickers with the `.NS` suffix.

## AI assistants disclosure

AI assistants (Claude and Gemini) were used to help plan and write parts of this code.

## Run locally

    pip install yfinance google-genai streamlit python-dotenv
    # create a .env file with: GEMINI_API_KEY=your_key
    python -m streamlit run app.py

## Limitations

- The manipulation filter is a basic keyword check, not a full defence
- Only 5 companies, no paper portfolio or risk limits yet
- Citations reference dates and numbers from the price data, not documents
- Built in a 24-hour sprint

## Disclaimer

For education and research only. This is **not investment advice**. Paper trading only. No returns are promised. Markets carry risk.