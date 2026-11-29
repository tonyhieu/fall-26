# STAT 31019 Homework 3

AI Usage Disclosure: LLMs were used in order to help when stuck on problems and to reformat this file from Markdown to LaTeX on Overleaf. Answers were NOT copied verbatim.

## Problem 1

Throughout this problem, we have $$r(w) = \begin{pmatrix} w+1 \\ -2w^2 + w - 1 \end{pmatrix}, \quad \nabla r(w) = \begin{pmatrix} 1 \\ -4w + 1 \end{pmatrix}, \quad r''(w) = \begin{pmatrix} 0 \\ -4 \end{pmatrix}.$$

### (a)

Expanding $f$ gives
$$
\begin{align}
  f(w) &= \frac{1}{2}\left[(w+1)^2 + (-2w^2 + w - 1)^2\right]\\
  &= \frac{1}{2}\left[(w^2 + 2w + 1) + (4w^4 - 4w^3 + 5w^2 - 2w + 1)\right]\\
  &= 2w^4 - 2w^3 + 3w^2 + 1.
\end{align}
$$

Thus, $f(0) = 1$ and $$f(w) - f(0) = w^2(2w^2 - 2w + 3).$$ The quadratic $2w^2 - 2w + 3$ has discriminant $4 - 24 < 0$ and a positive leading coefficient, so it is always positive. Therefore, $f(w) > f(0)$ for all $w \neq 0$, so $w^* = 0$ is a strict (and in fact global) minimizer. The residual at the minimizer is $$r(0) = \begin{pmatrix} 1 \\ -1 \end{pmatrix} \neq 0.$$

At $w^*=0$, $\nabla r(0) = (1, 1)^T$, so $$\nabla r(0)^T \nabla r(0) = 1 + 1 = 2.$$ Using the formula for $f''$ from Lecture 8,
$$
\begin{align}
  f''(0) &= \nabla r(0)^T\nabla r(0) + \sum_i r_i(0) r_i''(0)\\
  &= 2 + (1)(0) + (-1)(-4)\\
  &= 6,
\end{align}
$$
which matches differentiating $f$ directly ($f''(w) = 24w^2 - 12w + 6$). GN discards the second-order term $$\sum_i r_i(0) r_i''(0) = 4,$$ which Lecture 8 calls the "horrible" term. It is not close to zero here because $r(w^*) \neq 0$, so GN only keeps $2$ out of the true curvature $6$.

### (b)

Note that $f'(w) = \nabla r(w)^T r(w) = 8w^3 - 6w^2 + 6w$ (the derivative of the expansion in part (a)) and let $D(w) = \nabla r(w)^T\nabla r(w) = 1 + (1-4w)^2 \geq 1$, so $T(w) = w - \frac{f'(w)}{D(w)}$ is well-defined and differentiable everywhere. Since $f'(0) = 0$, $$T(0) = 0 - \frac{0}{2} = 0.$$

Using the quotient rule,
$$
\begin{align}
  T'(w) &= 1 - \frac{f''(w)D(w) - f'(w)D'(w)}{D(w)^2}\\
  T'(0) &= 1 - \frac{f''(0)D(0) - 0}{D(0)^2} && \text{($f'(0)=0$)}\\
  &= 1 - \frac{f''(0)}{D(0)} = 1 - \frac{6}{2} = -2.
\end{align}
$$

$T'$ is continuous (a rational function whose denominator $D^2 \geq 1$), so there exists some $\delta > 0$ such that $\left\vert T'(w) \right\vert \geq \frac{3}{2}$ for all $w \in (-\delta, \delta)$. For any $w \in (-\delta, \delta)$, the mean value theorem gives some $\xi$ between $0$ and $w$ (so $\xi \in (-\delta, \delta)$) such that $$\left\vert T(w) \right\vert = \left\vert T(w) - T(0) \right\vert = \left\vert T'(\xi) \right\vert \left\vert w \right\vert \geq \frac{3}{2}\left\vert w \right\vert.$$

For sake of contradiction, suppose that $0 < \left\vert w_0 \right\vert < \delta$ and $w_k \in (-\delta, \delta)$ for all $k$. Applying the inequality above inductively gives $$\left\vert w_k \right\vert \geq \left(\frac{3}{2}\right)^k \left\vert w_0 \right\vert \rightarrow \infty,$$ which contradicts $\left\vert w_k \right\vert < \delta$. Therefore, GN started at any $0 < \left\vert w_0 \right\vert < \delta$ must eventually leave $(-\delta, \delta)$; $w^*$ is a repelling fixed point of $T$.

Newton's method, on the other hand, satisfies the hypotheses of the quadratic convergence theorem from Lecture 6 on the ball $B = B_{1/8}(0)$:
- $f''(w) = 24w^2 - 12w + 6 \geq 6 - 12\left\vert w \right\vert \geq \frac{9}{2}$ on $B$, so $\mu = \frac{9}{2}$.
- $\left\vert f''(w) - f''(u) \right\vert = \left\vert 24(w+u) - 12 \right\vert \left\vert w - u \right\vert \leq (6 + 12)\left\vert w-u \right\vert$ on $B$, so $L_H = 18$.
- $r = \frac{1}{8} < \frac{2\mu}{L_H} = \frac{1}{2}$.

Therefore, for $w_0 \in B$, Newton's method satisfies $$\left\vert w_{k+1} - w^* \right\vert \leq \frac{L_H}{2\mu}\left\vert w_k - w^* \right\vert^2 = 2\left\vert w_k - w^* \right\vert^2,$$ which is quadratic convergence.

In Theorem (V) from Lecture 8, hypotheses (1) and (2) still hold: $\nabla r(w)^T\nabla r(w) = 1 + (1-4w)^2 \geq 1$ (so $\theta = 1$), and $\left\lVert \nabla r(w) - \nabla r(u) \right\rVert = 4\left\vert w-u \right\vert$ (so $\beta = 4$). Hypothesis (3), $r(w^*) = 0$, is the one that fails. In the proof of Theorem (V), $Je_k - r(w_k)$ is only bounded by $\frac{\beta}{2}\left\lVert e_k \right\rVert^2$ because $r(w^*) = 0$; here, an extra term $-(J^TJ)^{-1}J^Tr(w^*)$ remains. Since $\nabla r(w^*)^Tr(w^*) = f'(w^*) = 0$, this term is only linear in $e_k$ (instead of quadratic), and its coefficient is large enough ($\left\vert T'(0) \right\vert = 2 > 1$) that GN does not even converge locally.

### (c)

The LMM map is $T_\lambda(w) = w - \frac{f'(w)}{D(w) + \lambda}$. The denominator satisfies $D(w) + \lambda \geq 1 + \lambda > 0$, so the same computation as part (b) gives
$$
\begin{align}
  T_\lambda'(0) &= 1 - \frac{f''(0)}{D(0) + \lambda} && \text{($f'(0) = 0$)}\\
  &= 1 - \frac{6}{2 + \lambda}\\
  &= \frac{\lambda - 4}{\lambda + 2}.
\end{align}
$$

$w^*$ is locally attracting when $\left\vert T_\lambda'(0) \right\vert < 1$ (by the same mean value theorem argument as part (b), with $\left\vert T_\lambda' \right\vert \leq c < 1$ near $0$ giving $\left\vert w_{k+1} \right\vert \leq c \left\vert w_k \right\vert$). Since $\lambda + 2 > 0$,
$$
\begin{align}
  \left\vert \lambda - 4 \right\vert &< \lambda + 2\\
  -(\lambda + 2) < \lambda - 4 &< \lambda + 2.
\end{align}
$$
The right inequality ($-4 < 2$) always holds, and the left inequality gives $2 < 2\lambda \iff \lambda > 1$. Therefore, $w^*$ is locally attracting for every $\lambda > 1$. For $\lambda \in (0, 1)$, $T_\lambda'(0) < -1$ and $w^*$ is repelling like GN.

Plugging in $\lambda = 4$ gives $T_4'(0) = \frac{4-4}{4+2} = 0$. In this case, $$\nabla r(0)^T\nabla r(0) + \lambda = 2 + 4 = 6 = f''(0),$$ so the damping exactly replaces the discarded term $\sum_i r_i(0)r_i''(0) = 4$ from part (a). Thus, at $w^*$, the LMM step coincides with the Newton step, which is why $T_4'(0) = 0$ and the convergence is faster than linear.

This choice is not available in practice because it requires knowing the curvature $\sum_i r_i(w^*)r_i''(w^*)$ at the unknown solution $w^*$; if we could compute second derivatives of $r$, we would just run Newton's method. Lecture 8 makes the same point: the theorem suggests $\lambda_k \sim \left\lVert w_k - w^* \right\rVert$, which is unrealistic since $w^*$ is unknown. Instead, the adaptive rule uses the observable choice $$\lambda_k = \left\lVert r(w_k) \right\rVert.$$ Here, $\lambda_k \rightarrow \left\lVert r(0) \right\rVert = \sqrt{2} > 1$ as $w_k \rightarrow 0$, so the rule lands in the locally attracting regime with $$T_{\sqrt{2}}'(0) = \frac{\sqrt{2} - 4}{\sqrt{2} + 2} \approx -0.76,$$ giving linear (but not superlinear) convergence.

### (d)

The code is in `homework3.py`.

![1(d)](1d.png)

The iterates are:

| $k$ | GN | LMM $\lambda=2$ | LMM $\lambda=4$ | Newton |
|---|---|---|---|---|
| 0 | $1.0 \times 10^{-1}$ | $1.0 \times 10^{-1}$ | $1.0 \times 10^{-1}$ | $1.0 \times 10^{-1}$ |
| 1 | $-3.0 \times 10^{-1}$ | $-6.3 \times 10^{-2}$ | $-2.2 \times 10^{-3}$ | $-8.7 \times 10^{-3}$ |
| 2 | $1.4 \times 10^{-1}$ | $2.5 \times 10^{-2}$ | $-1.7 \times 10^{-6}$ | $-7.7 \times 10^{-5}$ |
| 3 | $-4.7 \times 10^{-1}$ | $-1.4 \times 10^{-2}$ | $-9.4 \times 10^{-13}$ | $-5.9 \times 10^{-9}$ |
| 4 | $6.6 \times 10^{-2}$ | $6.6 \times 10^{-3}$ | $\approx 10^{-17}$ | $\approx 10^{-17}$ |
| 8 | $2.4 \times 10^{-2}$ | $4.1 \times 10^{-4}$ | $\approx 10^{-17}$ | $\approx 10^{-18}$ |

Values below machine precision are floored at $10^{-16}$ in the plot.

- GN does not converge. Starting from $0.1$, the first step jumps to $-0.30$ (roughly $T'(0) = -2$ times $w_0$, plus higher-order terms), and the iterates then bounce around in $[-0.55, 0.55]$ with alternating signs. Whenever an iterate gets close to $0$, it gets pushed away again, as predicted by part (b).
- LMM with $\lambda = 2$ converges linearly with alternating signs. $T_2'(0) = -\frac{1}{2}$ from part (c), and the ratio $w_{k+1}/w_k$ is close to $-\frac{1}{2}$ (e.g. $4.1 \times 10^{-4} / -8.3 \times 10^{-4}$), so the plot is a straight line on the log axis.
- LMM with $\lambda = 4$ and Newton both converge superlinearly; the number of correct digits roughly doubles each iteration, and both reach machine precision by $k=4$. This matches part (c): $T_4'(0) = 0$ because $\lambda = 4$ makes the LMM step agree with Newton's step at $w^*$. LMM with $\lambda = 4$ is slightly faster than Newton here, which is a coincidence of the higher-order terms from this starting point.

## Problem 2

Throughout this problem, assume that $L_i > 0$ for all $i$ so that $p_i = \frac{L_i}{n\bar{L}} > 0$. Note that $\sum_i p_i = \frac{\sum_i L_i}{n\bar{L}} = 1$ and $np_i = \frac{L_i}{\bar{L}}$.

### (a)

Taking the expectation over $i \sim p$,
$$
\begin{align}
  \mathbb{E}_{i\sim p}\, g(w, i; \tilde{w}) &= \sum_{i=1}^n p_i \left(\nabla f(\tilde{w}) + \frac{\nabla f_i(w) - \nabla f_i(\tilde{w})}{np_i}\right)\\
  &= \nabla f(\tilde{w}) \sum_{i=1}^n p_i + \frac{1}{n}\sum_{i=1}^n \left(\nabla f_i(w) - \nabla f_i(\tilde{w})\right)\\
  &= \nabla f(\tilde{w}) + \nabla f(w) - \nabla f(\tilde{w}) && \text{($\textstyle\sum_i p_i = 1$, $\nabla f = \frac{1}{n}\sum_i \nabla f_i$)}\\
  &= \nabla f(w).
\end{align}
$$

Plugging in $w = \tilde{w}$ gives $$g(\tilde{w}, i; \tilde{w}) = \nabla f(\tilde{w}) + \frac{\nabla f_i(\tilde{w}) - \nabla f_i(\tilde{w})}{np_i} = \nabla f(\tilde{w})$$ for every $i$, so the estimator has no noise at the snapshot.

If $p$ is uniform, then $p_i = \frac{1}{n}$ and $np_i = 1$, so $$g(w, i; \tilde{w}) = \nabla f(\tilde{w}) + \nabla f_i(w) - \nabla f_i(\tilde{w}),$$ which is exactly the estimator from Lecture 11.

### (b)

We follow the proof of Theorem (SVRG variance) from Lecture 12, replacing $\varphi_i$ with $h_i$ and $L$ with $L_i$. By convexity of $f_i$, $$f_i(w) \geq f_i(w^*) + \langle \nabla f_i(w^*), w - w^* \rangle \implies h_i(w) \geq 0 \quad \forall w.$$ Additionally, $\nabla h_i(w) = \nabla f_i(w) - \nabla f_i(w^*)$, which is $L_i$-Lipschitz because $\nabla f_i$ is. Thus, $h_i$ is $L_i$-smooth, and the descent lemma from Lecture 2 with $\eta = \frac{1}{L_i}$ gives
$$
\begin{align}
  0 &\leq h_i\left(w - \frac{1}{L_i}\nabla h_i(w)\right) && \text{($h_i \geq 0$)}\\
  &\leq h_i(w) - \frac{1}{2L_i}\left\lVert \nabla h_i(w) \right\rVert^2 && \text{(Descent lemma)}\\
  \left\lVert \nabla f_i(w) - \nabla f_i(w^*) \right\rVert^2 &\leq 2L_i h_i(w).
\end{align}
$$

Also, averaging $h_i$ gives
$$
\begin{align}
  \frac{1}{n}\sum_{i=1}^n h_i(w) &= f(w) - f(w^*) - \langle \nabla f(w^*), w - w^* \rangle\\
  &= \Delta(w). && \text{($\nabla f(w^*) = 0$)}
\end{align}
$$

Now, define $a_i = \nabla f_i(w) - \nabla f_i(w^*)$ and $b_i = \nabla f_i(\tilde{w}) - \nabla f_i(w^*)$. Then, $$\mathbb{E}_{i\sim p}\left[\frac{b_i}{np_i}\right] = \frac{1}{n}\sum_{i=1}^n b_i = \nabla f(\tilde{w}) - \nabla f(w^*) = \nabla f(\tilde{w}),$$ so we can write $$g(w, i; \tilde{w}) = \frac{a_i}{np_i} - \left(\frac{b_i}{np_i} - \mathbb{E}_{j\sim p}\left[\frac{b_j}{np_j}\right]\right).$$

For any vector $c$ of the form $\frac{a_i}{np_i}$, the following holds:
$$
\begin{align}
  \mathbb{E}_{i\sim p}\left\lVert \frac{a_i}{np_i} \right\rVert^2 &= \sum_{i=1}^n p_i \cdot \frac{\left\lVert a_i \right\rVert^2}{n^2p_i^2}\\
  &= \frac{1}{n}\sum_{i=1}^n \frac{\left\lVert a_i \right\rVert^2}{np_i}\\
  &= \frac{\bar{L}}{n}\sum_{i=1}^n \frac{\left\lVert a_i \right\rVert^2}{L_i} && \text{($np_i = L_i / \bar{L}$)}\\
  &\leq \frac{\bar{L}}{n}\sum_{i=1}^n 2h_i(w) && \text{(First result)}\\
  &= 2\bar{L}\Delta(w).
\end{align}
$$
The same computation with $b_i$ gives $\mathbb{E}_{i\sim p}\left\lVert \frac{b_i}{np_i} \right\rVert^2 \leq 2\bar{L}\Delta(\tilde{w})$. Putting it together,
$$
\begin{align}
  \mathbb{E}_{i\sim p}\left\lVert g(w, i; \tilde{w}) \right\rVert^2 &\leq 2\mathbb{E}_{i\sim p}\left\lVert \frac{a_i}{np_i} \right\rVert^2 + 2\mathbb{E}_{i\sim p}\left\lVert \frac{b_i}{np_i} - \mathbb{E}\left[\frac{b_j}{np_j}\right] \right\rVert^2 && \text{($\left\lVert x + y \right\rVert^2 \leq 2\left\lVert x \right\rVert^2 + 2\left\lVert y \right\rVert^2$)}\\
  &\leq 2\mathbb{E}_{i\sim p}\left\lVert \frac{a_i}{np_i} \right\rVert^2 + 2\mathbb{E}_{i\sim p}\left\lVert \frac{b_i}{np_i} \right\rVert^2 && \text{($\mathbb{E}X \in \text{argmin}_c\, \mathbb{E}\left\lVert X - c \right\rVert^2$)}\\
  &\leq 4\bar{L}\Delta(w) + 4\bar{L}\Delta(\tilde{w})\\
  &= 4\bar{L}\left(\Delta(w) + \Delta(\tilde{w})\right).
\end{align}
$$

The key difference from Lecture 12 is that the $\frac{1}{np_i} = \frac{\bar{L}}{L_i}$ weight cancels the $L_i$ in each component's bound, so only the average $\bar{L}$ survives instead of $\max_i L_i$.

### (c)

The proof of the epoch-contraction theorem (Theorem (SVRG linear convergence) and Lemma (one-step)) from Lecture 12 uses the following properties:
1. Conditional unbiasedness: $\mathbb{E}\left[g_t \mid \mathcal{F}_{k,t}\right] = \nabla f(\tilde{w}_t)$, which kills the cross term when expanding $\left\lVert \tilde{w}_t - \eta g_t - w^* \right\rVert^2$.
2. Second moment bound: $\mathbb{E}\left[\left\lVert g_t \right\rVert^2 \mid \mathcal{F}_{k,t}\right] \leq 4L\left(\Delta(\tilde{w}_t) + \Delta(w_k)\right)$.
3. Convexity of $f$: $\langle \nabla f(\tilde{w}_t), \tilde{w}_t - w^* \rangle \geq \Delta(\tilde{w}_t)$, and Jensen's inequality for the averaged iterate $w_{k+1} = \frac{1}{T}\sum_t \tilde{w}_t$.
4. Quadratic growth (QG): $\left\lVert w_k - w^* \right\rVert^2 \leq \frac{2}{\mu}\Delta(w_k)$.

Since the inner indices are drawn independently from $p$, conditioned on $\mathcal{F}_{k,t}$, $\tilde{w}_t$ and the snapshot $w_k$ are fixed and $j_t \sim p$. Thus, part (a) gives property 1, and part (b) gives property 2 with $L$ replaced by $\bar{L}$. Property 3 only uses convexity of $f$, which holds since each $f_i$ is convex. Property 4 follows from $\mu$-strong convexity of $f$ via the quadratic growth proposition from Lecture 2. None of properties 1, 3, and 4 involve $L$, so $L$ only enters the proof through property 2. Therefore, the theorem holds with $L$ replaced by $\bar{L}$: for $\eta < \frac{1}{2\bar{L}}$, $$\mathbb{E}\left[\Delta(w_{k+1}) \mid \mathcal{F}_k\right] \leq \rho\,\Delta(w_k), \quad \rho = \frac{\frac{1}{\mu\eta T} + 2\bar{L}\eta}{1 - 2\bar{L}\eta}.$$

Now, plug in $\eta = \frac{1}{10\bar{L}}$ and $T = \left\lceil \frac{50\bar{L}}{\mu} \right\rceil \geq \frac{50\bar{L}}{\mu}$:
$$
\begin{align}
  \frac{1}{\mu\eta T} &\leq \frac{10\bar{L}}{\mu} \cdot \frac{\mu}{50\bar{L}} = \frac{1}{5}\\
  2\bar{L}\eta &= \frac{1}{5}\\
  \rho &\leq \frac{\frac{1}{5} + \frac{1}{5}}{1 - \frac{1}{5}} = \frac{1}{2}.
\end{align}
$$

Taking total expectations and applying the tower property inductively gives $$\mathbb{E}\left[f(w_K) - f^*\right] \leq 2^{-K}\Delta_0.$$ To get $2^{-K}\Delta_0 \leq \varepsilon$, it suffices to take $K = \left\lceil \log_2\left(\frac{\Delta_0}{\varepsilon}\right) \right\rceil$ epochs.

Each epoch requires $n$ component-gradient evaluations for the full gradient $\nabla f(w_k)$ and $2$ evaluations per inner step ($\nabla f_{j_t}(\tilde{w}_t)$ and $\nabla f_{j_t}(w_k)$). Sampling from $p$ does not require any gradient evaluations. Thus, each epoch costs $$n + 2T \leq n + 2\left(\frac{50\bar{L}}{\mu} + 1\right) = O\left(n + \frac{\bar{L}}{\mu}\right),$$ and the total cost is $$K \cdot O\left(n + \frac{\bar{L}}{\mu}\right) = O\left(\left(n + \frac{\bar{L}}{\mu}\right)\log\left(\frac{\Delta_0}{\varepsilon}\right)\right)$$ component-gradient evaluations.

### (d)

Each $f_i$ is a convex quadratic, with gradient and Hessian $$\nabla f_i(w) = a_i(a_i^Tw - y_i) + \lambda w, \quad \nabla^2 f_i(w) = a_ia_i^T + \lambda I \succeq 0.$$ For any $w, z$,
$$
\begin{align}
  \left\lVert \nabla f_i(w) - \nabla f_i(z) \right\rVert &= \left\lVert (a_ia_i^T + \lambda I)(w - z) \right\rVert\\
  &\leq \left\lVert a_ia_i^T + \lambda I \right\rVert_{\text{op}} \left\lVert w - z \right\rVert\\
  &= (\left\lVert a_i \right\rVert^2 + \lambda)\left\lVert w - z \right\rVert.
\end{align}
$$
The last line holds because $a_ia_i^T$ is symmetric PSD with eigenvalues $\left\lVert a_i \right\rVert^2$ (eigenvector $a_i$) and $0$ (on $a_i^\perp$), so the largest eigenvalue of $a_ia_i^T + \lambda I$ is $\left\lVert a_i \right\rVert^2 + \lambda$. Therefore, $L_i = \left\lVert a_i \right\rVert^2 + \lambda$ is valid.

Note that $A^TA = \sum_i a_ia_i^T$ is symmetric PSD, so all of its eigenvalues are nonnegative and the largest eigenvalue is at most the sum of all eigenvalues (the trace):
$$
\begin{align}
  L_f = \lambda_\max\left(\frac{A^TA}{n}\right) + \lambda &\leq \frac{1}{n}\text{tr}(A^TA) + \lambda\\
  &= \frac{1}{n}\sum_{i=1}^n \text{tr}(a_ia_i^T) + \lambda\\
  &= \frac{1}{n}\sum_{i=1}^n \left\lVert a_i \right\rVert^2 + \lambda\\
  &= \frac{1}{n}\sum_{i=1}^n (\left\lVert a_i \right\rVert^2 + \lambda) = \bar{L}.
\end{align}
$$
Since an average is at most its largest term, $\bar{L} = \frac{1}{n}\sum_i L_i \leq \max_i L_i = L_\max$. Therefore, $$L_f \leq \bar{L} \leq L_\max.$$

For the family of datasets, fix any $d \geq 1$ and any labels $y_i$, and let $$a_1 = \sqrt{n}\,e_1, \quad a_i = 0 \text{ for } i = 2, \ldots, n.$$ Then, $L_1 = n + \lambda$ and $L_i = \lambda$ for $i \geq 2$, so
$$
\begin{align}
  L_\max &= n + \lambda\\
  \bar{L} &= \frac{1}{n}\left((n + \lambda) + (n-1)\lambda\right) = 1 + \lambda\\
  \frac{L_\max}{\bar{L}} &= \frac{n + \lambda}{1 + \lambda} \rightarrow \infty \text{ as } n \rightarrow \infty.
\end{align}
$$
$\bar{L} = 1 + \lambda$ stays bounded. In this case, taking $\mu = \lambda$ (since $\nabla^2 f \succeq \lambda I$), uniform SVRG costs $O\left((n + \frac{n+\lambda}{\lambda})\log\frac{\Delta_0}{\varepsilon}\right)$, while sampling from $p$ costs $O\left((n + \frac{1+\lambda}{\lambda})\log\frac{\Delta_0}{\varepsilon}\right)$, since $p$ samples the single expensive component with probability $\frac{n+\lambda}{n(1+\lambda)}$.

## Problem 3

We will use Corollary (Prox optimality) from Lecture 14: $$w^+ = \text{prox}_{\eta h}(w) \iff \frac{w - w^+}{\eta} \in \partial h(w^+).$$ Since the prox is unique, it suffices to find a candidate $w^+$ and verify that $\frac{w - w^+}{\eta}$ is a subgradient of $h$ at $w^+$.

### (a)

First, let us find subgradients of $\left\lVert \cdot \right\rVert_2$.
- For $u \neq 0$, $g = \frac{u}{\left\lVert u \right\rVert}$ satisfies $$\left\lVert u \right\rVert + \left\langle \frac{u}{\left\lVert u \right\rVert}, z - u \right\rangle = \left\langle \frac{u}{\left\lVert u \right\rVert}, z \right\rangle \leq \left\lVert z \right\rVert \quad \forall z$$ by Cauchy-Schwarz, so $\frac{u}{\left\lVert u \right\rVert} \in \partial\left\lVert \cdot \right\rVert(u)$.
- For $u = 0$, any $g$ with $\left\lVert g \right\rVert \leq 1$ satisfies $0 + \langle g, z - 0 \rangle \leq \left\lVert g \right\rVert \left\lVert z \right\rVert \leq \left\lVert z \right\rVert$ by Cauchy-Schwarz, so $\{g : \left\lVert g \right\rVert \leq 1\} \subseteq \partial \left\lVert \cdot \right\rVert(0)$.

Multiplying the subgradient inequality by $\lambda > 0$ shows that $\lambda g \in \partial h(u)$ for each of these $g$.

The candidate is $$\text{prox}_{\eta h}(w) = \begin{cases} \left(1 - \frac{\eta\lambda}{\left\lVert w \right\rVert}\right)w, & \left\lVert w \right\rVert > \eta\lambda\\ 0, & \left\lVert w \right\rVert \leq \eta\lambda \end{cases} = \max\left\{0, 1 - \frac{\eta\lambda}{\left\lVert w \right\rVert}\right\} w.$$

- If $\left\lVert w \right\rVert \leq \eta\lambda$, then $w^+ = 0$ and $\frac{w - 0}{\eta} = \lambda \cdot \frac{w}{\eta\lambda}$. Since $\left\lVert \frac{w}{\eta\lambda} \right\rVert \leq 1$, this is in $\partial h(0)$.
- If $\left\lVert w \right\rVert > \eta\lambda$, then $w^+ = \left(1 - \frac{\eta\lambda}{\left\lVert w \right\rVert}\right)w \neq 0$ is a positive multiple of $w$, so $\frac{w^+}{\left\lVert w^+ \right\rVert} = \frac{w}{\left\lVert w \right\rVert}$. Then, $$\frac{w - w^+}{\eta} = \frac{1}{\eta} \cdot \frac{\eta\lambda}{\left\lVert w \right\rVert}w = \lambda\frac{w^+}{\left\lVert w^+ \right\rVert} \in \partial h(w^+).$$

Therefore, the candidate is the prox. This is the vector version of soft thresholding from Lecture 14: it shrinks the norm of $w$ by $\eta\lambda$ while keeping the direction, and sets the whole block to $0$ if $\left\lVert w \right\rVert \leq \eta\lambda$.

### (b)

Let $C = \{w : \left\lVert w \right\rVert_\infty \leq 1\} = [-1, 1]^d$, so $h = \iota_C$. From the indicator example in Lecture 14, for any $\eta > 0$, $$\text{prox}_{\eta h}(w) = \text{argmin}_{z \in C}\left\lVert z - w \right\rVert^2 = \text{proj}_C(w).$$

Since $\left\lVert z - w \right\rVert^2 = \sum_i (z_i - w_i)^2$ and the constraint $z \in C$ is $z_i \in [-1, 1]$ for each $i$ separately, we can minimize each coordinate independently: $$\min_{z_i \in [-1, 1]} (z_i - w_i)^2.$$
- If $w_i \in [-1, 1]$, then $z_i = w_i$ gives $0$, the smallest possible value.
- If $w_i > 1$, then $(z_i - w_i)^2 = (w_i - z_i)^2$ is decreasing in $z_i$ on $[-1, 1]$, so $z_i = 1$.
- If $w_i < -1$, then by symmetry $z_i = -1$.

Therefore, $$\left[\text{prox}_{\eta h}(w)\right]_i = \max\{-1, \min\{1, w_i\}\},$$ i.e., each coordinate is clipped to $[-1, 1]$. Note that $\eta$ does not matter.

### (c)

Let $\psi(t) = \left\vert t \right\vert^3$. Its derivative is $\psi'(t) = 3t\left\vert t \right\vert$, which is continuous and nondecreasing, so $\psi$ is differentiable and convex. Therefore, $h(w) = \alpha\sum_i \psi(w_i)$ is differentiable and convex with $$\nabla h(w)_i = 3\alpha w_i\left\vert w_i \right\vert.$$ By the first-order characterization of convexity, $\nabla h(u) \in \partial h(u)$, so by prox optimality it suffices to find $u$ with $$\frac{w - u}{\eta} = \nabla h(u) \iff w_i - u_i = 3\alpha\eta\, u_i\left\vert u_i \right\vert \quad \forall i.$$ This decouples into a scalar equation for each coordinate. Fix $i$ and write $t = w_i$, $s = u_i$.

- If $t = 0$, then $s = 0$ works.
- If $t > 0$, then $s > 0$: if $s \leq 0$, the left side $t - s > 0$ while the right side $3\alpha\eta s\left\vert s \right\vert \leq 0$. So, the equation becomes $$3\alpha\eta s^2 + s - t = 0 \implies s = \frac{-1 + \sqrt{1 + 12\alpha\eta t}}{6\alpha\eta},$$ taking the positive root.
- If $t < 0$, by symmetry ($s \mapsto -s$, $t \mapsto -t$), $s = -\frac{-1 + \sqrt{1 + 12\alpha\eta \left\vert t \right\vert}}{6\alpha\eta}$.

Combining the cases,
$$
\begin{align}
  \left[\text{prox}_{\eta h}(w)\right]_i &= \text{sign}(w_i)\frac{\sqrt{1 + 12\alpha\eta\left\vert w_i \right\vert} - 1}{6\alpha\eta}\\
  &= \frac{2w_i}{1 + \sqrt{1 + 12\alpha\eta\left\vert w_i \right\vert}}, && \text{(Multiply by the conjugate)}
\end{align}
$$
where the second form also covers $w_i = 0$. Unlike part (a), this never sets a nonzero coordinate to exactly $0$; it only shrinks each coordinate toward $0$, and shrinks large coordinates more aggressively.

## Problem 4

Throughout this problem, let $\phi_w(u) = f(u) + \frac{1}{2\eta}\left\lVert u - w \right\rVert^2$ so that $f_\eta(w) = \min_u \phi_w(u) = \phi_w(\text{prox}_{\eta f}(w))$. Let $f^* = \min f$, attained at some $w^*$. We will also use the algebraic identity $$(\star) \quad \left\lVert (1-t)a + tb \right\rVert^2 = (1-t)\left\lVert a \right\rVert^2 + t\left\lVert b \right\rVert^2 - t(1-t)\left\lVert a - b \right\rVert^2,$$ which follows from expanding both sides.

### (a)

For any $w$ and $u$, $\phi_w(u) \geq f(u) \geq f^*$, so $f_\eta(w) \geq f^*$. Also, choosing $u = w$ gives $f_\eta(w) \leq f(w)$. Combining both,
$$
\begin{align}
  f^* \leq f_\eta(w^*) \leq f(w^*) = f^*,
\end{align}
$$
so $\min f_\eta = f^*$, and every minimizer of $f$ is a minimizer of $f_\eta$.

Conversely, suppose $f_\eta(w) = f^*$ and let $p = \text{prox}_{\eta f}(w)$. Then, $$f^* = f(p) + \frac{1}{2\eta}\left\lVert p - w \right\rVert^2 \geq f^* + \frac{1}{2\eta}\left\lVert p - w \right\rVert^2,$$ so $\left\lVert p - w \right\rVert = 0$ and $p = w$. Plugging back in gives $f(w) = f^*$, so $w$ is a minimizer of $f$. Therefore, $f$ and $f_\eta$ have the same minimum value and the same minimizers.

### (b)

Since $f$ is proper, there is some $\bar{u}$ with $f(\bar{u}) < \infty$. For any $w$, $$f^* \leq f_\eta(w) \leq \phi_w(\bar{u}) = f(\bar{u}) + \frac{1}{2\eta}\left\lVert \bar{u} - w \right\rVert^2 < \infty,$$ so $f_\eta$ is finite everywhere.

For convexity, take $w, z \in \mathbb{R}^d$ and $\theta \in [0, 1]$. Let $p = \text{prox}_{\eta f}(w)$ and $q = \text{prox}_{\eta f}(z)$, both of which have finite $f$ values since $f_\eta$ is finite. Choosing $u = \theta p + (1-\theta)q$ in the definition of $f_\eta$,
$$
\begin{align}
  f_\eta(\theta w + (1-\theta)z) &\leq f(\theta p + (1-\theta)q) + \frac{1}{2\eta}\left\lVert \theta(p - w) + (1-\theta)(q - z) \right\rVert^2\\
  &\leq \theta f(p) + (1-\theta)f(q) + \frac{1}{2\eta}\left\lVert \theta(p - w) + (1-\theta)(q - z) \right\rVert^2 && \text{(Convexity of $f$)}\\
  &\leq \theta f(p) + (1-\theta)f(q) + \frac{\theta}{2\eta}\left\lVert p - w \right\rVert^2 + \frac{1-\theta}{2\eta}\left\lVert q - z \right\rVert^2 && \text{($\star$, dropping the nonpositive term)}\\
  &= \theta f_\eta(w) + (1-\theta)f_\eta(z).
\end{align}
$$
Therefore, $f_\eta$ is convex.

### (c)

Following the hint, let us first show that $\phi_w$ grows quadratically around its minimizer $p = \text{prox}_{\eta f}(w)$: $$(\dagger) \quad \phi_w(u) \geq \phi_w(p) + \frac{1}{2\eta}\left\lVert u - p \right\rVert^2 \quad \forall u.$$ If $f(u) = \infty$ this is trivial, so assume $f(u) < \infty$. For $t \in (0, 1)$, since $p$ minimizes $\phi_w$,
$$
\begin{align}
  \phi_w(p) &\leq \phi_w((1-t)p + tu)\\
  &= f((1-t)p + tu) + \frac{1}{2\eta}\left\lVert (1-t)(p - w) + t(u - w) \right\rVert^2\\
  &\leq (1-t)f(p) + tf(u) + \frac{1}{2\eta}\left[(1-t)\left\lVert p - w \right\rVert^2 + t\left\lVert u - w \right\rVert^2 - t(1-t)\left\lVert u - p \right\rVert^2\right] && \text{(Convexity of $f$, $\star$)}\\
  &= (1-t)\phi_w(p) + t\phi_w(u) - \frac{t(1-t)}{2\eta}\left\lVert u - p \right\rVert^2\\
  t\phi_w(p) &\leq t\phi_w(u) - \frac{t(1-t)}{2\eta}\left\lVert u - p \right\rVert^2\\
  \phi_w(p) &\leq \phi_w(u) - \frac{1-t}{2\eta}\left\lVert u - p \right\rVert^2.
\end{align}
$$
Letting $t \rightarrow 0$ gives $(\dagger)$.

Now, let $p = \text{prox}_{\eta f}(w)$ and $q = \text{prox}_{\eta f}(z)$. Applying $(\dagger)$ to $\phi_w$ at $u = q$ and to $\phi_z$ at $u = p$ and adding,
$$
\begin{align}
  \phi_w(q) + \phi_z(p) &\geq \phi_w(p) + \phi_z(q) + \frac{1}{\eta}\left\lVert p - q \right\rVert^2\\
  \left\lVert q - w \right\rVert^2 + \left\lVert p - z \right\rVert^2 - \left\lVert p - w \right\rVert^2 - \left\lVert q - z \right\rVert^2 &\geq 2\left\lVert p - q \right\rVert^2. && \text{(The $f(p)$, $f(q)$ terms cancel; multiply by $2\eta$)}
\end{align}
$$
Expanding the left side, the $\left\lVert p \right\rVert^2$, $\left\lVert q \right\rVert^2$, $\left\lVert w \right\rVert^2$, and $\left\lVert z \right\rVert^2$ terms cancel, leaving
$$
\begin{align}
  -2\langle q, w \rangle - 2\langle p, z \rangle + 2\langle p, w \rangle + 2\langle q, z \rangle &= 2\langle p - q, w - z \rangle.
\end{align}
$$
Therefore, $$\langle \text{prox}_{\eta f}(w) - \text{prox}_{\eta f}(z), w - z \rangle \geq \left\lVert \text{prox}_{\eta f}(w) - \text{prox}_{\eta f}(z) \right\rVert^2.$$

To show that the prox is 1-Lipschitz, apply Cauchy-Schwarz to the left side: $$\left\lVert p - q \right\rVert^2 \leq \langle p - q, w - z \rangle \leq \left\lVert p - q \right\rVert \left\lVert w - z \right\rVert.$$ If $p = q$, then $\left\lVert p - q \right\rVert = 0 \leq \left\lVert w - z \right\rVert$. Otherwise, dividing by $\left\lVert p - q \right\rVert > 0$ gives $\left\lVert p - q \right\rVert \leq \left\lVert w - z \right\rVert$.

### (d)

Let $p = \text{prox}_{\eta f}(w)$ and $g = \frac{w - p}{\eta}$. Following the hint, we first show $g \in \partial f(p)$. From $(\dagger)$, for any $u$,
$$
\begin{align}
  f(u) &\geq f(p) + \frac{1}{2\eta}\left(\left\lVert p - w \right\rVert^2 + \left\lVert u - p \right\rVert^2 - \left\lVert u - w \right\rVert^2\right)\\
  &= f(p) + \frac{1}{2\eta}\left(-2\langle u - p, p - w \rangle\right) && \text{($\left\lVert u - w \right\rVert^2 = \left\lVert u - p \right\rVert^2 + 2\langle u - p, p - w \rangle + \left\lVert p - w \right\rVert^2$)}\\
  &= f(p) + \langle g, u - p \rangle,
\end{align}
$$
so $g \in \partial f(p)$. This is the same as Corollary (Prox optimality) from Lecture 14.

Now, take any $z$ and let $q = \text{prox}_{\eta f}(z)$. We bound $f_\eta(z) - f_\eta(w) - \langle g, z - w \rangle$ from above and below.

Upper bound: choosing $u = p$ in the definition of $f_\eta(z)$,
$$
\begin{align}
  f_\eta(z) - f_\eta(w) &\leq \left(f(p) + \frac{1}{2\eta}\left\lVert p - z \right\rVert^2\right) - \left(f(p) + \frac{1}{2\eta}\left\lVert p - w \right\rVert^2\right)\\
  &= \frac{1}{2\eta}\left(\left\lVert (p - w) - (z - w) \right\rVert^2 - \left\lVert p - w \right\rVert^2\right)\\
  &= \frac{1}{2\eta}\left(2\langle w - p, z - w \rangle + \left\lVert z - w \right\rVert^2\right)\\
  &= \langle g, z - w \rangle + \frac{1}{2\eta}\left\lVert z - w \right\rVert^2.
\end{align}
$$

Lower bound: let $a = q - z$ and $b = p - w$, so $g = -\frac{b}{\eta}$ and $q - p = (z - w) + a - b$. Then,
$$
\begin{align}
  f_\eta(z) - f_\eta(w) &= f(q) - f(p) + \frac{1}{2\eta}\left(\left\lVert a \right\rVert^2 - \left\lVert b \right\rVert^2\right)\\
  &\geq \langle g, q - p \rangle + \frac{1}{2\eta}\left(\left\lVert a \right\rVert^2 - \left\lVert b \right\rVert^2\right) && \text{($g \in \partial f(p)$)}\\
  &= \langle g, z - w \rangle - \frac{1}{\eta}\langle b, a - b \rangle + \frac{1}{2\eta}\left(\left\lVert a \right\rVert^2 - \left\lVert b \right\rVert^2\right)\\
  &= \langle g, z - w \rangle + \frac{1}{2\eta}\left(\left\lVert a \right\rVert^2 - 2\langle a, b \rangle + \left\lVert b \right\rVert^2\right)\\
  &= \langle g, z - w \rangle + \frac{1}{2\eta}\left\lVert a - b \right\rVert^2\\
  &\geq \langle g, z - w \rangle.
\end{align}
$$

Combining both bounds, $$0 \leq f_\eta(z) - f_\eta(w) - \langle g, z - w \rangle \leq \frac{1}{2\eta}\left\lVert z - w \right\rVert^2.$$ The remainder is $O(\left\lVert z - w \right\rVert^2)$, so it vanishes faster than $\left\lVert z - w \right\rVert$ as $z \rightarrow w$. Therefore, $f_\eta$ is differentiable at $w$ with $$\nabla f_\eta(w) = g = \frac{w - \text{prox}_{\eta f}(w)}{\eta}.$$

Lastly, for any $w, z$,
$$
\begin{align}
  \left\lVert \nabla f_\eta(w) - \nabla f_\eta(z) \right\rVert &= \frac{1}{\eta}\left\lVert (w - z) - (\text{prox}_{\eta f}(w) - \text{prox}_{\eta f}(z)) \right\rVert\\
  &\leq \frac{1}{\eta}\left(\left\lVert w - z \right\rVert + \left\lVert \text{prox}_{\eta f}(w) - \text{prox}_{\eta f}(z) \right\rVert\right) && \text{(Triangle inequality)}\\
  &\leq \frac{2}{\eta}\left\lVert w - z \right\rVert, && \text{(Part (c))}
\end{align}
$$
so $\nabla f_\eta$ is Lipschitz and thus continuous. Therefore, $f_\eta$ is continuously differentiable, even though $f$ itself may be nonsmooth or take the value $+\infty$.
