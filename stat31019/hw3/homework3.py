import matplotlib.pyplot as plt
import numpy as np

def r(w):
    return np.array([w + 1, -2 * w**2 + w - 1])

def jac(w):
    return np.array([1.0, -4 * w + 1])

def grad_f(w):
    return jac(w) @ r(w)

def hess_f(w):
    # J^T J + sum_i r_i(w) r_i''(w), with r'' = (0, -4)
    return jac(w) @ jac(w) + r(w)[1] * (-4)

def gn(w):
    return w - grad_f(w) / (jac(w) @ jac(w))

def lmm(lam):
    return lambda w: w - grad_f(w) / (jac(w) @ jac(w) + lam)

def newton(w):
    return w - grad_f(w) / hess_f(w)

if __name__ == "__main__":
    w0, K = 0.1, 8
    methods = {
        "GN": gn,
        r"LMM $\lambda=2$": lmm(2.0),
        r"LMM $\lambda=4$": lmm(4.0),
        "Newton": newton,
    }

    fig, ax = plt.subplots(figsize=(7, 4.5))
    for name, T in methods.items():
        ws = [w0]
        for _ in range(K):
            ws.append(T(ws[-1]))
        print(name, [f"{w:.3e}" for w in ws])
        # floor at machine epsilon so exact zeros show up on the log axis
        ax.semilogy(range(K + 1), np.maximum(np.abs(ws), 1e-16), "o-", label=name)

    ax.set_xlabel("iteration $k$")
    ax.set_ylabel(r"$|w_k|$")
    ax.set_title("1(d): GN vs. LMM vs. Newton from $w_0 = 0.1$")
    ax.legend()
    fig.tight_layout()
    fig.savefig("1d.png", dpi=150)
    plt.show()
