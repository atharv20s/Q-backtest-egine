import os
import json
from openai import OpenAI

def summarize_results(metrics: dict, notes: str = "") -> str:
    """
    Summarizes backtest results using a local LLM (Ollama) or GPT fallback.
    Input: metrics dict from performance.py
    Output: human-readable 5–10 line summary.
    """
    prompt = f"""
You are a quant research assistant.
Summarize the trading backtest results concisely.
Discuss:
- Profitability
- Risk and volatility
- Drawdowns
- Sharpe/Calmar interpretation
- Improvement ideas

Metrics:
{json.dumps(metrics, indent=2)}

Notes: {notes}
"""

    # 1️⃣ Use Ollama locally (no API key required)
    try:
        client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
        resp = client.chat.completions.create(
            model="llama3",  # You can replace with mistral/phi3
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        return resp.choices[0].message.content
    except Exception as e:
        print(f"[Ollama not available: {e}]")

    # 2️⃣ Try OpenAI fallback (if API key set)
    if os.getenv("OPENAI_API_KEY"):
        try:
            client = OpenAI()
            resp = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
            )
            return resp.choices[0].message.content
        except Exception as e:
            print(f"[OpenAI fallback error: {e}]")

    # 3️⃣ Fallback static summary
    return _fallback(metrics)


def _fallback(m: dict) -> str:
    """Default smart summary if no model/API is available."""
    return (
        "Backtest Summary (no LLM available):\n"
        f"- Cumulative Return: {m.get('cum_return',0):.2%}\n"
        f"- Annualized Return: {m.get('ann_return',0):.2%}\n"
        f"- Annualized Volatility: {m.get('ann_vol',0):.2%}\n"
        f"- Sharpe Ratio: {m.get('sharpe',0):.2f}\n"
        f"- Max Drawdown: {m.get('max_drawdown',0):.2%}\n"
        "Insights: SMA crossover captures trends but struggles in sideways markets.\n"
        "Try a volatility filter, slower window, or add short-side logic.\n"
    )
