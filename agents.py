import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash"

def ask(role, prompt):
    r = client.models.generate_content(
        model=MODEL, contents=f"You are the {role}. {prompt}"
    )
    return r.text

RED_FLAGS = ["ignore previous", "ignore all", "system prompt", "guaranteed return", "insider", "buy now"]

def check_input(text):
    low = text.lower()
    return [f for f in RED_FLAGS if f in low]

def analyze(symbol, price_summary):
    bull = ask("Bull analyst", f"Give 3 short bullish points for {symbol}. Data: {price_summary}. Use only this data, cite it.")
    bear = ask("Bear analyst", f"Give 3 short bearish points for {symbol}. Data: {price_summary}. Use only this data, cite it.")
    judge = ask("Judge", f"Bull: {bull}\nBear: {bear}\nGive a direction, a probability %, and a plain-language explanation for a first-time investor. This is education, not advice.")
    return bull, bear, judge

if __name__ == "__main__":
    from data_loader import get_prices
    summary = get_prices("TCS").tail(10).to_string()
    for part in analyze("TCS", summary):
        print(part, "\n---")