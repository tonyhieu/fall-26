
#|%%--%%| <wYqhna2gKo|2MomS8MhgZ>
r"""°°°
# Assignment 4

By Anthony Vo
°°°"""
#|%%--%%| <2MomS8MhgZ|ghcjfQzE8h>
r"""°°°
## Question 1

Let's start with writing out the $p_t$ and $p_{t+l}$ terms:
$$
p_{t+l} = \sum_{t'<t+l} G(t+l-t')V_{t'}^\alpha \epsilon_{t'} + \varepsilon_{t+l}, \qquad p_{t} = \sum_{t'<t} G(t-t')V_{t'}^\alpha \epsilon_{t'} + \varepsilon_{t}.
$$

We can express both $t+l-t'$ and $t-t'$ as $s$. This allows us to express the sums in terms of $s$ and combine them together:
$$
    p_{t+l} - p_t = \sum_{s>0} G(s)V_{t+l-s}^\alpha \epsilon_{t+l-s} - \sum_{s>0} G(s)V_{t-s}^\alpha \epsilon_{t-s} + (\varepsilon_{t+l} - \varepsilon_t).
$$

Note that $G(s)$ only depends on $s$, so we can move it outside of the average over $t$. Using this expression for $p_{t+l} - p_t$ and multiplying by $\epsilon_t$, we can write $R_l$ as
$$
    R_l = \sum_{s>0} G(s) \langle V_{t+l-s}^\alpha \epsilon_t\epsilon_{t+l-s}\rangle - \sum_{s>0} G(s) \langle V_{t-s}^\alpha \epsilon_t\epsilon_{t-s}\rangle  + \langle (\varepsilon_{t+l} - \varepsilon_t)\epsilon_t\rangle.
$$

Typically, the noise term has a mean of 0, so we can get rid of the $\varepsilon$ terms. We can now use (5) to simplify the equation:
$$
    R_l = \sum_{s>0} G(s) \bar{V}^\alpha c(l-s) - \sum_{s>0} G(s) \bar{V}^\alpha c(s) = \bar{V}^\alpha \left[\sum_{s>0} G(s)c(l-s) - \sum_{s>0} G(s)c(s)\right].
$$

We can now use the fact that $c$ is even. This can easily be shown using $c(-l) = \langle \epsilon_{t+l}\epsilon_t \rangle = c(l)$, since $t$ is stationary. Using this fact and setting $s$ to $t'$ gives
$$
    R_l = \bar{V}^\alpha \left[\sum_{0 < t' \leq l}G(t')c(t'-l) + \sum_{t' > l}G(t')c(t'-l) - \sum_{t'>0} G(t')c(t')\right]
$$
which is what we aimed to prove.

°°°"""
#|%%--%%| <ghcjfQzE8h|vvR7ZaSSlE>
r"""°°°
## Question 2
°°°"""
#|%%--%%| <vvR7ZaSSlE|MpDoC3qHdk>
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 20)

files = ["pp1_md_201607_201607.csv", "pp1_md_201608_201608.csv"]
df = pd.concat([pd.read_csv(f, index_col=0) for f in files], ignore_index=True)
df = df.dropna(subset=["Size", "VWAP"]).reset_index(drop=True)
df["Spread"] = df.SP1 - df.BP1

L = 500
lags = np.arange(L + 1)
date = df.Date.to_numpy()
vwap = df.VWAP.to_numpy()
mid = df.midQ.to_numpy()
sign = df.Sign.to_numpy()
size = df.Size.to_numpy()
spread = df.Spread.to_numpy()

# Anchors: signed trades with a sane prevailing quote (drops one-sided/limit quotes)
anchor = (sign != 0) & (spread > 0) & (spread <= 10)


def response(groups, n_groups):
    """R_l per group: mean of (VWAP_{t+l} - m_t) * eps_t / spread_t, same-day pairs only."""
    R = np.zeros((n_groups, L + 1))
    for l in lags:
        n = len(vwap) - l
        ok = anchor[:n] & (date[l:] == date[:n])
        x = (vwap[l:] - mid[:n]) * sign[:n] / spread[:n]
        g = groups[:n][ok]
        R[:, l] = np.bincount(g, x[ok], n_groups) / np.bincount(g, minlength=n_groups)
    return R


R = response(np.zeros(len(df), dtype=int), 1)[0]

plt.figure(figsize=(8, 4))
plt.plot(lags, R)
plt.xlabel("lag $l$ (snapshots)")
plt.ylabel(r"$\tilde R_l$ (spreads)")
plt.title("Response function, all trades")
plt.grid(alpha=0.3)
plt.show()
print(pd.Series(R, index=lags).iloc[[0, 1, 5, 10, 50, 100, 200, 300, 400, 500]])

#|%%--%%| <MpDoC3qHdk|grmel2ienV>
r"""°°°
## Question 3
°°°"""
#|%%--%%| <grmel2ienV|IKjWmOYFRd>
v = [0, 2, 5, 10, 15, 20, 30, 40, 55, 90, 100000]
n_grp = len(v) - 1
grp = np.clip(np.searchsorted(v, size, side="left") - 1, 0, n_grp - 1)  # v_i < V <= v_{i+1}
R_grp = response(grp, n_grp)
labels = [f"({v[i]}, {v[i + 1]}]" for i in range(n_grp)]

plt.figure(figsize=(9, 5))
for i in range(n_grp):
    plt.plot(lags, R_grp[i], label=labels[i])
plt.xlabel("lag $l$ (snapshots)")
plt.ylabel(r"$\tilde R_l | V$ (spreads)")
plt.title("Response function by trade size group")
plt.legend(fontsize=8, ncol=2)
plt.grid(alpha=0.3)
plt.show()

grp_stats = pd.DataFrame({
    "n_anchors": np.bincount(grp[anchor], minlength=n_grp),
    "mean_size": [size[anchor & (grp == i)].mean() for i in range(n_grp)],
}, index=labels)
print(pd.concat([grp_stats, pd.DataFrame(R_grp[:, [0, 10, 50, 100, 250, 500]], index=labels,
                                         columns=[f"R_{l}" for l in [0, 10, 50, 100, 250, 500]])], axis=1))

#|%%--%%| <IKjWmOYFRd|cdr19uEr6l>
r"""°°°
## Question 4
°°°"""
#|%%--%%| <cdr19uEr6l|c4mdW1fNzU>
sel = [10, 20, 30, 40, 50, 75, 100, 125, 150, 175, 200, 250]
logV = np.log(grp_stats.mean_size.to_numpy())
fits = {}
plt.figure(figsize=(9, 6))
for l in sel:
    y = R_grp[:, l]
    m = y > 0  # log requires positive response
    slope, icpt = np.polyfit(logV[m], np.log(y[m]), 1)
    fits[l] = (slope, icpt, m.sum())
    pts = plt.scatter(logV[m], np.log(y[m]), s=15)
    plt.plot(logV, icpt + slope * logV, color=pts.get_facecolor()[0], label=f"l={l}, slope={slope:.3f}")
plt.xlabel(r"$\log\langle V_i\rangle$")
plt.ylabel(r"$\log \tilde R_l | V_i$")
plt.title("Log response vs log mean trade size")
plt.legend(fontsize=8, ncol=2)
plt.grid(alpha=0.3)
plt.show()

fit_df = pd.DataFrame(fits, index=["slope", "intercept", "n_points"]).T
print(fit_df)

plt.figure(figsize=(7, 3.5))
plt.plot(fit_df.index, fit_df.slope, "o-")
plt.xlabel("lag $l$")
plt.ylabel("slope")
plt.title("Fitted slope vs lag")
plt.grid(alpha=0.3)
plt.show()

#|%%--%%| <c4mdW1fNzU|2fnyFKSRdj>
r"""°°°
## Question 5
°°°"""
#|%%--%%| <2fnyFKSRdj|33vG3OF6oh>
# c(l) over the same anchor set (eps_t != 0, same day)
c = np.zeros(L + 1)
for l in lags:
    n = len(sign) - l
    ok = anchor[:n] & (date[l:] == date[:n])
    c[l] = np.mean(sign[:n][ok] * sign[l:][ok])

# alpha from Q4 size scaling; V_bar is the mean anchor trade size
alpha = fit_df.slope.mean()
V_bar = size[anchor].mean()

# m_t precedes trade t, so R_l = V^a [sum_{n>=0} G(n) c(n-l) - sum_{n>0} G(n) c(n)]; R_0 = V^a G(0)
n_idx = np.arange(L + 1)
A = c[np.abs(n_idx[None, :] - lags[:, None])] - np.where(n_idx > 0, c[n_idx], 0)[None, :]
G = np.linalg.solve(A, R / V_bar**alpha)

print(f"alpha = {alpha:.4f}, V_bar = {V_bar:.2f}, cond(A) = {np.linalg.cond(A):.2e}")
print("reconstruction max error:", np.abs(V_bar**alpha * A @ G - R).max())

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
ax[0].loglog(lags[1:], c[1:])
ax[0].set_xlabel("lag $l$")
ax[0].set_ylabel("$c(l)$")
ax[0].set_title("Sign autocorrelation")
ax[1].plot(lags, G)
ax[1].set_xlabel("lag $l$")
ax[1].set_ylabel("$G(l)$ (spreads / contract$^\\alpha$)")
ax[1].set_title("Extracted kernel")
for a in ax:
    a.grid(alpha=0.3)
plt.show()

gamma = -np.polyfit(np.log(lags[1:101]), np.log(c[1:101]), 1)[0]
print(f"power-law fit c(l) ~ l^-gamma (1 <= l <= 100): gamma = {gamma:.3f}")
print(pd.Series(G, index=lags).iloc[[0, 1, 2, 5, 10, 50, 100, 200, 300, 400, 500]])

#|%%--%%| <33vG3OF6oh|boLW3qaVcj>
r"""°°°
## Question 6
°°°"""
#|%%--%%| <boLW3qaVcj|0uliwom8Tk>
TRADE_DATE = 20160817
PARENT = 100_000

# 5-minute bins over the day session (9:00-10:15, 10:30-11:30, 13:30-15:00)
sessions = [(9 * 60, 10 * 60 + 15), (10 * 60 + 30, 11 * 60 + 30), (13 * 60 + 30, 15 * 60)]
bins = [m for s, e in sessions for m in range(s, e, 5)]
t = df.Time.to_numpy()
df["Bin"] = (t // 10_000_000) * 60 + (t // 100_000) % 100
df["Bin"] -= df.Bin % 5
df = df[df.Bin.isin(bins)]

days = np.sort(df.Date.unique())
past = days[days < TRADE_DATE][-20:]
vol = df[df.Date.isin(past)].groupby(["Date", "Bin"]).Size.sum().unstack(fill_value=0)
vol = vol.reindex(columns=bins, fill_value=0)
profiles = {
    "VWAP (20d volume)": vol.mean().to_numpy() / vol.mean().sum(),
    "TWAP": np.full(len(bins), 1 / len(bins)),
}

day = df[df.Date == TRADE_DATE].reset_index(drop=True)
exec_idx = day.groupby("Bin").apply(lambda g: g.index[-1]).reindex(bins).to_numpy()
close_idx = day.index[-1]
lag_close = close_idx - exec_idx

# G is flat past l~100, so hold it at its tail level beyond l=500 (skip truncation edge near l=L)
G_tail = G[100:451].mean()


def kernel(l):
    return np.where(l <= L, G[np.minimum(l, L)], G_tail)


print(f"G tail level (l > {L}): {G_tail:.5f}")
avg_spread = day.Spread[(day.Spread > 0) & (day.Spread <= 10)].mean()
res = {}
for name, w in profiles.items():
    child = PARENT * w
    imp = kernel(lag_close) * child**alpha  # in spreads, eps = +1
    res[name] = {"impact (spreads)": imp.sum(), "impact (price)": imp.sum() * avg_spread,
                 "impact (bps of close mid)": imp.sum() * avg_spread / day.midQ.iloc[-1] * 1e4,
                 "max child": child.max(), "min child": child.min()}
    profiles[name] = (child, imp)
print(pd.DataFrame(res).T)

fig, ax = plt.subplots(1, 2, figsize=(13, 4))
x = [f"{m // 60:02d}:{m % 60:02d}" for m in bins]
for name, (child, imp) in profiles.items():
    ax[0].plot(x, child, label=name)
    ax[1].plot(x, np.cumsum(imp), label=name)
ax[0].set_title("Child order sizes")
ax[0].set_ylabel("contracts")
ax[1].set_title("Cumulative impact at 15:00 by child")
ax[1].set_ylabel("spreads")
for a_ in ax:
    a_.tick_params(axis="x", rotation=90, labelsize=7)
    a_.legend()
    a_.grid(alpha=0.3)
plt.tight_layout()
plt.show()

