import numpy as np
import pandas as pd

TRADING_DAYS = 252

def _ann_return_from_daily(daily_returns: pd.Series) -> float:
    if daily_returns.empty: return 0.0
    mu = daily_returns.mean()
    return float((1 + mu) ** TRADING_DAYS - 1)

def equity_to_metrics(equity_df: pd.DataFrame):
    equity = equity_df["equity"].astype(float)
    rets = equity.pct_change().dropna()
    if rets.empty:
        return {"cum_return":0.0,"ann_return":0.0,"ann_vol":0.0,"sharpe":0.0,"max_drawdown":0.0,"calmar":0.0}
    cum_return = float(equity.iloc[-1] / equity.iloc[0] - 1.0)
    sigma_daily = float(rets.std(ddof=1)) if len(rets) > 1 else 0.0
    ann_vol = sigma_daily * np.sqrt(TRADING_DAYS)
    ann_ret = _ann_return_from_daily(rets)
    sharpe = (rets.mean() / (sigma_daily + 1e-16)) * np.sqrt(TRADING_DAYS) if sigma_daily > 0 else 0.0
    peaks = equity.cummax()
    dd = (peaks - equity) / peaks
    mdd = float(dd.max()) if not dd.empty else 0.0
    calmar = (ann_ret / mdd) if mdd > 0 else float("nan")
    return {"cum_return":cum_return,"ann_return":float(ann_ret),"ann_vol":float(ann_vol),
            "sharpe":float(sharpe),"max_drawdown":float(mdd),"calmar":float(calmar)}
