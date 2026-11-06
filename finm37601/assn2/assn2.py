r"""°°°
# Assignment 2

Written by Anthony Vo
°°°"""
# |%%--%%| <vrVQJQTodp|a7xRau8Deh>

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm
import glob

# |%%--%%| <a7xRau8Deh|aRfvluKuvL>

def load(ticker):
    files = sorted(glob.glob(f"data/{ticker}_md_*.csv.gz"))
    return pd.concat([pd.read_csv(f, index_col=0) for f in files], ignore_index=True)

def build(df):
    mid = ((df["BP1"] + df["SP1"]) / 2).where((df["BP1"] > 0) & (df["SP1"] > 0))
    df["mid"] = mid.groupby(df["date"]).ffill()
    df["prev_mid"] = df.groupby("date")["mid"].shift(1)
    tr = df[df["lastPx"].notna()].dropna(subset=["prev_mid"]).copy()
    tr["x"] = np.sign(tr["lastPx"] - tr["prev_mid"])
    tr["r"] = tr.groupby("date")["prev_mid"].shift(-1) / tr["prev_mid"] - 1
    return tr.dropna(subset=["r"])[["date", "time", "r", "x"]]

def add_lags(tr, maxlag):
    g = tr.groupby("date")
    for k in range(1, maxlag + 1):
        tr[f"r_{k}"] = g["r"].shift(k)
        tr[f"x_{k}"] = g["x"].shift(k)
    return tr.dropna()

def fit_hasbrouck(tr, l=10, m=10, n=10, o=10, maxlag=10):
    d = add_lags(tr.copy(), maxlag)
    X1 = d[[f"r_{k}" for k in range(1, l + 1)] + ["x"] + [f"x_{k}" for k in range(1, m + 1)]]
    X2 = d[[f"r_{k}" for k in range(1, n + 1)] + [f"x_{k}" for k in range(1, o + 1)]]
    returns = sm.OLS(d["r"], sm.add_constant(X1)).fit()  # eq (1)
    trades = sm.OLS(d["x"], sm.add_constant(X2)).fit()  # eq (2)
    return returns, trades

def coef_table(returns, trades):
    # map statsmodels names to Hasbrouck names
    def split(params, r_name, x_name):
        out = {r_name: {}, x_name: {}}
        for name, v in params.drop("const").items():
            var, _, k = name.partition("_")
            out[r_name if var == "r" else x_name][int(k or 0)] = v
        return out
    t = pd.DataFrame({**split(returns.params, "a", "c"), **split(trades.params, "b", "d")})
    return t.sort_index()[["a", "b", "c", "d"]].rename_axis("k")

def show_results(returns, trades):
    print(coef_table(returns, trades).round(4).to_string())
    print(f"\nR2  return (1): {returns.rsquared:.4f}  (adj {returns.rsquared_adj:.4f})")
    print(f"R2  trade  (2): {trades.rsquared:.4f}  (adj {trades.rsquared_adj:.4f})")

# |%%--%%| <aRfvluKuvL|Oi0uJsA53o>
r"""°°°
## Question 1
°°°"""
# |%%--%%| <Oi0uJsA53o|PFpQ3Gs34N>

df_by_stock = {s: build(load(s)) for s in ["0050", "0056", "2330"]}

# |%%--%%| <PFpQ3Gs34N|F4Hy070IW4>

returns, trades = fit_hasbrouck(df_by_stock["0050"])
show_results(returns, trades)

# |%%--%%| <F4Hy070IW4|2Gs066htOi>

returns, trades = fit_hasbrouck(df_by_stock["0056"])
show_results(returns, trades)

# |%%--%%| <2Gs066htOi|MwnAQXQ9u9>

returns, trades = fit_hasbrouck(df_by_stock["2330"])
show_results(returns, trades)

# |%%--%%| <MwnAQXQ9u9|EpV22IiC8W>
r"""°°°
## Question 2
°°°"""
# |%%--%%| <EpV22IiC8W|oQdvyalzUC>

def grid_search(tr, maxlag=10):
    d = add_lags(tr.copy(), maxlag)
    r_lags = lambda p: [f"r_{k}" for k in range(1, p + 1)]
    x_lags = lambda p: [f"x_{k}" for k in range(1, p + 1)]
    bic_returns, bic_trades = {}, {}
    for i in range(maxlag + 1):
        for j in range(maxlag + 1):
            X1 = sm.add_constant(d[r_lags(i) + ["x"] + x_lags(j)])
            X2 = sm.add_constant(d[r_lags(i) + x_lags(j)])
            bic_returns[(i, j)] = sm.OLS(d["r"], X1).fit().bic
            bic_trades[(i, j)] = sm.OLS(d["x"], X2).fit().bic
    l, m = min(bic_returns, key=lambda p: bic_returns[p])
    n, o = min(bic_trades, key=lambda p: bic_trades[p])
    return {"l": l, "m": m, "n": n, "o": o,
            "bic_returns": bic_returns[(l, m)], "bic_trades": bic_trades[(n, o)]}

# |%%--%%| <oQdvyalzUC|HN4gvQMW0T>

stock_params = {}
stock_params["0050"] = grid_search(df_by_stock["0050"])

# |%%--%%| <HN4gvQMW0T|hLXbV1z9tX>

stock_params["0056"] = grid_search(df_by_stock["0056"])

# |%%--%%| <hLXbV1z9tX|Ce7OKyO9OF>

stock_params["2330"] = grid_search(df_by_stock["2330"])

# |%%--%%| <Ce7OKyO9OF|fsGnSDJ4DC>

for k, v in stock_params.items():
    print(f"Stock {k} parameters: {v}")

# |%%--%%| <fsGnSDJ4DC|RXOq4p4cnv>
r"""°°°
BIC (Bayesian Information Criterion) is a metric the compares different models and how well they fit the data. It is calculated as:
$$
\text{BIC} = k \ln n - 2 \ln \hat{L},
$$
where $k$ is the number of parameters, $n$ is the number of observation, and $\hat{L}$ is the maximum likelihood. Lower BIC is better, and more parameters penalizes the BIC.

`grid_search` searches all combinations of $l$, $m$, $n$, and $o$ to determine the model with the lowest BIC. We can see that, generally, more parameters is better, aside from 5 being optimal for $l$ for Stock 0050.
°°°"""
# |%%--%%| <RXOq4p4cnv|SoD2Y7rYe8>
r"""°°°
## Question 3
°°°"""
# |%%--%%| <SoD2Y7rYe8|BGwQaGw3hN>

def impulse_response(returns, trades, steps=20):
    a = np.array([returns.params.get(f"r_{k}", 0.0) for k in range(steps)])
    c = np.array([returns.params.get(f"x_{k}" if k else "x", 0.0) for k in range(steps)])
    b = np.array([trades.params.get(f"r_{k}", 0.0) for k in range(steps)])
    d = np.array([trades.params.get(f"x_{k}", 0.0) for k in range(steps)])
    r, x = np.zeros(steps), np.zeros(steps)
    for t in range(steps):
        x[t] = 1.0 if t == 0 else sum(b[k] * r[t - k] + d[k] * x[t - k] for k in range(1, t + 1))
        r[t] = sum(a[k] * r[t - k] for k in range(1, t + 1)) + sum(c[k] * x[t - k] for k in range(t + 1))
    return r, x

def plot_irf(fits, steps=20):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
    for stock, (returns, trades) in fits.items():
        r, x = impulse_response(returns, trades, steps)
        ax1.plot(np.cumsum(r) * 1e4, marker="o", ms=3, label=stock)
        ax2.plot(x, marker="o", ms=3, label=stock)
    ax1.set(title="Cumulative mid-quote response", xlabel="trades after shock", ylabel="bps")
    ax2.set(title="Trade sign response $x_t$", xlabel="trades after shock")
    for ax in (ax1, ax2):
        ax.axhline(0, color="gray", lw=0.5)
        ax.legend()
    fig.tight_layout()
    plt.show()

# |%%--%%| <BGwQaGw3hN|lCTOpYRnJV>

fits = {}
for s, p in stock_params.items():
   fits[s] = fit_hasbrouck(df_by_stock[s], l=p["l"], m=p["m"], n=p["n"], o=p["o"])

plot_irf(fits, steps=50)

# |%%--%%| <lCTOpYRnJV|W6jpdkbMWP>
r"""°°°
For Stocks 0050 and 0056, the immediate impact at $t = 0$ is large (about 0.25 bps and 0.4 bps for 0056 and 0050, respectively), and the cumulative response flattens out soon after. This means the market absorbs the information in a trade almost immediately. For Stock 2330, the immediate impact is small (about 0.05 bps), but the price continues to rise over subsequent trades. This means the market absorbs the information gradually, as seen in the steady increase in the cumulative mid-quote response.
°°°"""
# |%%--%%| <W6jpdkbMWP|DNa9oLF4N9>
r"""°°°
## Question 4
°°°"""
# |%%--%%| <DNa9oLF4N9|pSSrsVcHPl>

def micro_features(df):
   q = df[(df.BP1 > 0) & (df.SP1 > 0)]
   mid, spread = (q.BP1 + q.SP1) / 2, q.SP1 - q.BP1
   tick = (q.SP5 - q.SP1).div(4).mode()[0]
   tr = df[df.lastPx.notna() & (df["size"] > 0)]
   secs = (tr.time // 10**7) * 3600 + (tr.time // 10**5 % 100) * 60 + tr.time % 10**5 / 1000
   m1 = q.assign(mid=mid, mn=q.time // 10**5).groupby(["date", "mn"]).mid.last()
   return pd.Series({
       "tick_bps": tick / mid.median() * 1e4,
       "spread_ticks": (spread / tick).mean(),
       "pct_1tick": ((spread / tick).round() == 1).mean(),
       "spread_bps": (spread / mid).mean() * 1e4,
       "vol_1min_bps": m1.groupby(level=0).pct_change().std() * 1e4,
       "trades_per_day": len(tr) / tr.date.nunique(),
       "mean_gap_s": secs.groupby(tr.date).diff().mean(),
       "size_mean": tr["size"].mean(),
       "size_p99": tr["size"].quantile(0.99),
       "BV1_med": q.BV1.median(),
       "SV1_med": q.SV1.median(),
   })

def summarize(df):
   q = df[(df.BP1 > 0) & (df.SP1 > 0)]
   tick = (q.SP5 - q.SP1).div(4).mode()[0]
   tr = df[df.lastPx.notna() & (df["size"] > 0) & (df.time > 90010000)]
   secs = (tr.time // 10**7) * 3600 + (tr.time // 10**5 % 100) * 60 + tr.time % 10**5 / 1000
   return {
       "sizes": tr["size"].values,
       "spread_ticks": ((q.SP1 - q.BP1) /
tick).round().clip(upper=5).value_counts(normalize=True).sort_index(),
       "bid_depth": [q[f"BV{i}"].mean() for i in range(1, 6)],
       "ask_depth": [q[f"SV{i}"].mean() for i in range(1, 6)],
       "gaps": secs.groupby(tr.date).diff().dropna().values,
       "per_30min": (secs // 1800 * 0.5).value_counts().sort_index() / tr.date.nunique(),
   }

def plot_features(summ):
   stocks = list(summ)
   fig, axes = plt.subplots(2, 2, figsize=(12, 8))

   ax = axes[0, 0]
   for s in stocks:
       x = np.sort(summ[s]["sizes"])
       ax.step(x, 1 - np.arange(len(x)) / len(x), where="post", label=s)
   ax.set(xscale="log", yscale="log", title="Trade size distribution", xlabel="lots", ylabel="P(size >= s)")

   ax = axes[0, 1]
   w = 0.8 / len(stocks)
   for i, s in enumerate(stocks):
       sp = summ[s]["spread_ticks"]
       ax.bar(sp.index + (i - 1) * w, sp.values, width=w, label=s)
   ax.set(title="Bid-ask spread", xlabel="spread (ticks, 5 = 5+)", xticks=range(1, 6), ylabel="fraction of quotes")

   ax = axes[1, 0]
   for s in stocks:
       x = np.sort(np.clip(summ[s]["gaps"], 1e-3, None))
       ax.step(x, np.arange(1, len(x) + 1) / len(x), where="post", label=s)
   ax.set(xscale="log", title="Time between trades", xlabel="seconds", ylabel="P(gap <= t)")

   ax = axes[1, 1] 
   for s in stocks:
       p = summ[s]["per_30min"]
       ax.plot(p.index, p.values, marker="o", ms=3, label=s)
   ax.set(title="Trade arrivals per 30 min (avg day)", xlabel="hour of day", ylabel="trades")

   for ax in axes.flat:
       ax.legend()
   fig.tight_layout()
   plt.show()

def plot_depth(summ):
   fig, axes = plt.subplots(1, len(summ), figsize=(4 * len(summ), 3.5))
   for ax, (s, d) in zip(axes, summ.items()):
       lv = np.arange(1, 6)
       ax.barh(lv, [-v for v in d["bid_depth"]], color="tab:green", label="bid")
       ax.barh(lv, d["ask_depth"], color="tab:red", label="ask")
       ax.axvline(0, color="k", lw=0.5)
       ax.set(title=s, xlabel="avg lots (bid < 0 < ask)", ylabel="level", yticks=lv)
       ax.invert_yaxis()
       ax.legend()
   fig.tight_layout()
   plt.show()

def coef_summary(fits):
   rows = {}
   for s, (ret, trd) in fits.items():
       t = coef_table(ret, trd)
       rows[s] = {"c_0": t.c[0], "sum c_k (k>=1)": t.c[1:].sum(),
                  "sum a_k": t.a.sum(), "sum b_k": t.b.sum(), "sum d_k": t.d.sum(),
                  "R2 ret": ret.rsquared, "R2 trd": trd.rsquared}
   return pd.DataFrame(rows)

# |%%--%%| <pSSrsVcHPl|02aLHXkdG5>

summ = {s: summarize(load(s)) for s in ["0050", "0056", "2330"]}
plot_features(summ)
plot_depth(summ)

# |%%--%%| <02aLHXkdG5|ig1mywFDhX>

pd.DataFrame({s: micro_features(load(s)) for s in ["0050", "0056", "2330"]})

# |%%--%%| <ig1mywFDhX|sUUTqOvXYv>

def pct_trades_move_mid(tr):
   return (tr["r"] != 0).mean() * 100

pd.Series({s: pct_trades_move_mid(df_by_stock[s]) for s in df_by_stock}).round(1)

# |%%--%%| <sUUTqOvXYv|44JKXVWq5b>

coef_summary(fits)

# |%%--%%| <44JKXVWq5b|l7RDFCieFg>
r"""°°°
We can see that, for Stocks 0050 and 0056, the time between trades is higher, and there are fewer bids and asks closer to the mid point. Additionally, trades are larger-sized, as shown by the average lots. This means that the market for these stocks is less liquid than that of Stock 2330; this is why the impulse response function shows that abnormal trades have a larger immediate impact but can be easily absorbed due to the small tick-size and ease of moving the mid-point (as seen by the 17.0% and 13.9% of trades that move the mid-point). One piece of evidence that also points to this is the sum of the $c_k$ values for these stocks. $c$ represents how much the quote responds to trades, and we can see that the initial response ($c_0$) is higher in magnitude (0.42 and 0.26 bps) while the sum of the later responses is negative (-0.20 and -0.07 bps), indicative of the impulse response function flattening out. 

For Stock 2330, the market is more liquid, with smaller trade sizes, lower time between trades, and large queues at the best bid and ask. This explains why an abnormal trade has a lower immediate impact but the cumulative mid-quote response gradually increases - the information is slowly revealed through consequent trades because fewer trades can move the mid-point (0.8%), as the tick-size is large. This can be seen in the value of $c_0$ and $\sum_{k\neq0} c_k$: the initial response ($c_0$) is lower in magnitude compared to Stocks 0050 and 0056 (0.06 bps), but their sum is positive as $k$ increases (0.10 bps), indicating a gradual increase in the cumulative mid-quote response.
°°°"""
