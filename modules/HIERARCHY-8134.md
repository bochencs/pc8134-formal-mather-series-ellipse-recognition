# Direct curvature hierarchy, leading constants, and density parametrization for both length-billiard models

This self-contained module supplies the formal curvature hierarchy, the exact leading constants \(d_k\), and the formal density parametrization used in `ANALYTICITY-8134.md`, `LOCAL-8134.md`, and `ROUND-8134.md` for **both** the inner (inscribed-perimeter) and outer (circumscribed-perimeter) length-billiard models.

## 1. Lazutkin coordinate and formal density parametrization

Fix a smooth positively curved planar table with support function \(h(\theta)\), radius of curvature \(r(\theta) = h(\theta) + h''(\theta) > 0\), and perimeter \(P = 2\pi\langle h\rangle = 2\pi\langle r\rangle\), where \(\langle\cdot\rangle\) denotes normalized integration over a period of length \(2\pi\). Set \(c_* = \langle r^{1/3}\rangle\), define the Lazutkin coordinate \(x \in \mathbb{R}/2\pi\mathbb{Z}\) by \(dx/d\theta = r^{1/3}/c_*\), and put \(U(x) = \log(d\theta/dx)\). Then
\[
 \langle e^U\rangle = 1, \qquad r(\theta(x)) = c_*^3 e^{-3U(x)}, \qquad
 g(x) := |\gamma'(x)| = r(\theta(x))\theta'(x) = c_*^3 e^{-2U(x)},
\]
with boundary derivative \(\gamma'(x) = g(x) T(\theta(x))\), \(T(\theta) = (-\sin\theta, \cos\theta)\), and \(\theta'(x) = e^{U(x)}\).

For any smooth degree-one increasing circle lift \(y(t)\), define the positive mean-one inverse-lift density \(a(x) := (y^{-1})'(x)\) (\(\langle a\rangle = 1\)). Because \(y^{-1}\) is determined by \(a\) up to an additive constant (which shifts the input \(t\) and leaves periodic means unchanged), working with \(a\) is formally equivalent to working with lifts \(y\). The translated point expressed in \(x\) is \(T_s(x) := y(y^{-1}(x) + s)\), which is the time-\(s\) flow of the vector field \(a^{-1}\partial_x\); its formal displacement series is
\[
 T_s(x) - x = \sum_{j\ge 1} \frac{s^j}{j!}\,(a^{-1}\partial_x)^{j-1} a^{-1}. \tag{H1}
\]
Let \(D(x, z)\) denote the model's step-difference generating kernel after subtracting the linear perimeter term:
- **Inner model**: \(D^{\rm in}(x, z) = \text{arc}(x, z) - \text{chord}(x, z)\), extended smoothly near the diagonal by signing the chord.
- **Outer model**: \(D^{\rm out}(\theta(x), \theta(z)) = \int_{\theta(x)}^{\theta(z)} r(\vartheta)\bigl(\frac{\cos(\vartheta - (\theta(x)+\theta(z))/2)}{\cos((\theta(z)-\theta(x))/2)} - 1\bigr)\,d\vartheta\) (obtained by integrating \(L_h(\alpha,\beta) - \int_\alpha^\beta h\) by parts against \(r = h + h''\) as in `ROUND-8134.md` (3) and `PROOF-8134.md` §2).

In either model, write the formal Taylor expansion near the diagonal as \(c_*^{-3} D(x, x + h_1) = \sum_{m\ge 0} A_m(x) h_1^{m+3}\). Changing variables \(x = y(t)\) in the normalized one-step mean \(\langle D(y(t), y(t+s))\rangle / (c_*^3 s^3)\) yields the formal density functional
\[
 \mathcal{A}(a, s) = \left\langle a(x)\sum_{m\ge 0} s^m A_m(x)\left(\frac{T_s(x) - x}{s}\right)^{m+3}\right\rangle. \tag{H2}
\]
The functional \(\mathcal{A}(a, s)\) is even in \(s\) (reversing orientation \(s \mapsto -s\) sends \(T_s\) to \(T_{-s}\) and leaves the normalized periodic mean invariant). At \(s = 0\), \(\mathcal{A}(a, 0) = A_0 \langle a^{-2}\rangle\) with \(A_0 = 1/24\) (inner) and \(A_0 = 1/12\) (outer). On mean-zero perturbations \(\dot a\) around \(a = 1\), the Euler derivative linearized at \(a = 1\) is multiplication by \(6 A_0 > 0\) (\(1/4\) in the inner model, \(1/2\) in the outer model). Consequently, the formal stationary density
\[
 a(x, s) = 1 + \sum_{j\ge 1} a_j(x) s^{2j}, \qquad \langle a_j\rangle = 0,
\]
exists uniquely to all orders, and matches the formal stationary lifts \(y(x, s)\) of `PROOF-8134.md` §2 and `INNER-8134.md` §1 term by term (determining the formal Mather expansion \(c_*^3 \sum_{k\ge 0} F_k s^{2k+3}\) after removing the linear perimeter term).

## 2. Differential-degree hierarchy and leading structure (both models)

We verify that in **both** models, each \(A_m(x)\) is a differential polynomial of total differential degree at most \(m\) in derivatives of \(U\) (counting \(U^{(r)}\) with degree \(r\)) with smooth coefficients in \(U\), and that its top-degree part (degree exactly \(m\)) has **constant** coefficients (independent of \(U(x)\)):

- **Inner model**: Multiply numerator and denominator of \(D^{\rm in}(x, x+h_1) = \int_0^{h_1} g(x+v)\,dv - \bigl|\int_0^{h_1} g(x+v) T(\theta(x+v))\,dv\bigr|\) by the sum of the arc and chord, substitute \(v = \tau h_1\), and expand \(\bigl|\int_0^1 g_\tau T(\theta_\tau)\,d\tau\bigr|^2 = \int_0^1\!\!\int_0^1 g_\tau g_\sigma \cos(\theta_\tau - \theta_\sigma)\,d\tau\,d\sigma\) (with \(g_\tau = g(x+\tau h_1)\), \(\theta_\tau = \theta(x+\tau h_1)\)):
  \[
   \frac{D^{\rm in}(x, x+h_1)}{h_1^3}
   = \frac{\displaystyle\int_0^1\!\!\int_0^1 g_\tau g_\sigma \frac{1 - \cos(\theta_\tau - \theta_\sigma)}{h_1^2}\,d\tau\,d\sigma}
          {\displaystyle\int_0^1 g_\tau\,d\tau + \left|\int_0^1 g_\tau T(\theta_\tau)\,d\tau\right|}. \tag{H3}
  \]
  Since \(1 - \cos(\Delta\theta) = \frac12(\Delta\theta)^2 + O((\Delta\theta)^4)\) and \(\Delta\theta / h_1 = \int_\sigma^\tau e^{U(x+t h_1)}\,dt\), we have
  \[
   \frac{1 - \cos(\theta_\tau - \theta_\sigma)}{h_1^2}
   = \frac12\left(\int_\sigma^\tau e^{U(x+t h_1)}\,dt\right)^2 + \text{terms with }\ge 2\text{ extra powers of }h_1.
  \]
  Replacing the chord average in the denominator of (H3) by the arc average \(\int_0^1 g_\tau\,d\tau\) likewise introduces at least two extra powers of \(h_1\), which lowers the available differential degree by at least two. In the remaining top-degree expression, the angular factor contributes \(e^{2U(x)}\), the two speed factors contribute \(c_*^6 e^{-4U(x)}\), and the denominator contributes \(2c_*^3 e^{-2U(x)}\), so all undifferentiated factors \(e^{U(x)}\) cancel identically after dividing by \(c_*^3\). Expanding the shifted ratios \(e^{U(x+t h_1) - U(x)}\) in \(h_1\) therefore produces differential polynomials in derivatives of \(U\) alone with constant coefficients, with \(A_0^{\rm in} = \frac14 \int_0^1\!\!\int_0^1 (\tau-\sigma)^2\,d\tau\,d\sigma = 1/24\).
- **Outer model**: Writing \(\vartheta = \theta(x + v)\) on \([x, x+h_1]\) gives \(r(\vartheta)\,d\vartheta = c_*^3 e^{-2U(x+v)}\,dv\) and
  \[
   \frac{\cos(\vartheta - (\alpha+\beta)/2)}{\cos((\beta-\alpha)/2)} - 1
   = \frac{(\vartheta - \alpha)(\beta - \vartheta)}{2} + \text{terms with }\ge 2\text{ extra angular powers},
  \]
  where \(\alpha = \theta(x)\), \(\beta = \theta(x+h_1)\). Again \(e^{2U(x)}\) from the two angular differences cancels \(e^{-2U(x)}\) from \(r(\vartheta)\,d\vartheta/c_*^3\), so the top-degree part of \(A_m^{\rm out}\) has constant coefficients and \(A_0^{\rm out} = \frac12\int_0^1 v(1-v)\,dv = 1/12\).

Now substitute (H1) into (H2). The coefficient of \(s^j\) in \(\mathcal{A}(a, s)\) has total differential degree at most \(j\) in \((U, a)\), with top-degree coefficients depending only on \(a\). Taking the Euler derivative in \(a\) preserves this degree bound (integrating by parts redistributes the \(l\) derivatives removed from \(\delta a^{(l)}\), and mean-zero projection adds only normalized integrals). Because the linearized operator at \(a = 1\) is the constant \(6 A_0 \ne 0\), induction in \(j\) shows that each \(a_j\) has differential degree at most \(2j\) (with constant top-degree coefficients and possible products of integrals), and substituting \(a(x, s)\) into (H2) yields the same structure for \(F_k\) with total differential degree at most \(2k\).

Integrating by parts in each integral eliminates every derivative of order \(> k\) (since by the degree bound \(2k\), all remaining factors in such a term have order \(< k\), so shifting one derivative off the highest factor strictly decreases the maximum order). Any remaining term linear in \(U^{(k)}\) has complementary differential degree at most \(k\): for \(k=1\), \(\langle f(U) U'\rangle = 0\); for \(k\ge 2\), the complementary factor can contain \(U^{(k-1)}\) at most once (with at most one factor of \(U'\) when \(k\ge 3\), or as \((U^{(k-1)})^m\) when \(k=2\)), so integrating the primitive of \(U^{(k)}(U^{(k-1)})^m\) by parts against the remaining derivatives (which have order \(\le k-2\)) lowers all derivative orders to at most \(k-1\). Thus **every** linear occurrence of \(U^{(k)}\) is reduced by integration by parts to derivatives of order at most \(k-1\). Only a quadratic occurrence \((U^{(k)})^2\) exhausts the full degree \(2k\) and therefore carries a constant coefficient \(d_k\) (two separate integrated factors of positive degree \(< 2k\) cannot produce \((U^{(k)})^2\)). This proves, for both models and every \(k \ge 1\),
\[
 F_k = d_k \left\langle |U^{(k)}|^2\right\rangle + \mathcal{R}_k, \tag{H4}
\]
where \(\mathcal{R}_k\) is a finite sum of products of integrals of smooth functions of \(U\) times differential monomials in derivatives through order \(k-1\) of total differential degree at most \(2k\).

## 3. Exact leading constants \(d_k\) and first nonconstant coefficients \(F_1\)

Take the circular perturbation \(h(\theta) = 1 + \tau v(\theta)\) with \(v(\theta) = \cos(n\theta)\), \(n \ge 2\), and differentiate twice at \(\tau = 0\). On the coordinate side, \(r = 1 - \tau(n^2-1)v\), so \(\dot c_* = 0\), \(\dot U = \frac{n^2-1}{3} v\), \(\ddot c_* = O(n^4)\), and \(\ddot U = O(n^4)\) in sup norm. In the second \(\tau\)-derivative of \(\mathcal{R}_k\) in (H4), the first variation acting on \(\ddot U\) sees only its mean (since \(U \equiv 0\) at the circle), and quadratic terms in \(\dot U\) have at most \(2(k-1)\) derivatives on two copies of \(\dot U\) (degree at most \(2k+2\) in \(n\)). Hence the leading \(n^{2k+4}\) term of \(\ddot F_k|_{\tau=0}\) comes exclusively from \(d_k \langle |U^{(k)}|^2\rangle\), with coefficient \(\frac{2}{9} d_k n^{2k+4}\langle v^2\rangle\) (since \(\frac{d^2}{d\tau^2}\langle |U^{(k)}|^2\rangle|_{\tau=0} = 2\langle |\dot U^{(k)}|^2\rangle = \frac{2}{9} n^{2k}(n^2-1)^2\langle v^2\rangle\)).

1. **Inner model** (\(d_k^{\rm in}\) and \(F_1^{\rm in}\)): By `INNER-8134.md` §1, the dual generating function \(L_h(y, z) = -2h((y+z)/2)\sin((z-y)/2)\) gives the formal negative inscribed perimeter per step to all orders. Because the perimeter term is linear in \(h\), its second variation vanishes. Put \(t = s/2\). At the circle \(h \equiv 1\), the uniform lift is stationary for every \(s\), with lift Hessian \(\frac12\sin t\,\langle (a(x+s) - a(x))^2\rangle\) (eigenvalue \(2\sin t\sin^2(nt)\) on modes \(\pm n\)) and mixed shape-lift derivative Fourier coefficient \(2i[\sin(nt)\cos t - n\cos(nt)\sin t] v_n\) at mode \(n\) (by differentiating \(L_v(x, x+s)\) in both endpoints and shifting the second term by \(-s\)). Differentiating the stationary value twice at \(\tau = 0\) (using linearity of \(L_h\) in \(h\)) gives the second variation of \(-B^{\rm in}(h)\) (equivalently of \((P - M)/q\) per step, since \(P\) is linear in \(h\)):
   \[
    -\frac{2}{\sin t}\bigl(\cos t - n\sin t\cot(nt)\bigr)^2\langle v^2\rangle.
   \]
   In its coefficient of \(s^{2k+3}\) (recall \(s = 2t\)), the leading power \(n^{2k+4}\) is
   \[
    -\frac{2}{2^{2k+3}} n^{2k+4} [z^{2k+4}](1 - z\cot z)^2 \langle v^2\rangle,
   \]
   since all other factors from \(\cos t\), \((\sin t)/t\), or \(t/\sin t\) introduce extra powers of \(t^2\) and lower the degree in \(n\). Matching against \(\frac{2}{9} d_k^{\rm in} n^{2k+4}\langle v^2\rangle\) proves
   \[
    d_k^{\rm in} = -\frac{9}{2^{2k+3}}[z^{2k+4}](1 - z\cot z)^2 < 0 \qquad (k \ge 1). \tag{H5}
   \]
   Strict negativity holds for every \(k \ge 1\) because \(F(z) = 1 - z\cot z\) satisfies \(z F' = z^2 - F + F^2\) with \([z^2]F = 1/3 > 0\), so induction yields strictly positive Taylor coefficients at every positive even order. In particular, \(1 - z\cot z = \frac{z^2}{3} + \frac{z^4}{45} + O(z^6)\) gives \([z^6](1-z\cot z)^2 = 2/135\) and \(d_1^{\rm in} = -\frac{9}{32}\cdot\frac{2}{135} = -\frac{1}{240} = -\frac{8}{1920}\). For a constant profile \(U(x) \equiv U_0\) (a circle of radius \(r = c_*^3 e^{-3U_0}\)), an arc of angle \(\Delta\theta = e^{U_0}s\) satisfies
   \[
    \frac{r(\Delta\theta - 2\sin(\Delta\theta/2))}{c_*^3 s^3} = \frac{1}{24} - \frac{e^{2U_0}}{1920} s^2 + O(s^4).
   \]
   Because the degree-2 term in \(F_1^{\rm in}\) has constant coefficients (so the linear \(U''\) term integrates to zero) and stationarizing \(a = 1 + a_1 s^2 + \dots\) changes \(\mathcal{A}(a, s)\) only at \(O(s^4)\) (as \(\mathcal{A}(a,0) = \langle a^{-2}\rangle/24\) is stationary at \(a = 1\)), it follows directly that
   \[
    F_1^{\rm in} = -\frac{1}{1920}\left\langle 8(U')^2 + e^{2U}\right\rangle. \tag{H6}
   \]
2. **Outer model** (\(d_k^{\rm out}\) and \(F_1^{\rm out}\)): By `PROOF-8134.md` (9) and `ROUND-8134.md` §1, the circle Hessian at \(u = s/2\) is \(-\frac{\langle v^2\rangle}{\sec^2 u\tan u}\bigl(\frac{n\tan u}{\sin(nu)} - \cos(nu)\sec^2 u\bigr)^2\), and matching the leading \(n^{2k+4}\) coefficient against \(\frac{2}{9} d_k^{\rm out} n^{2k+4}\langle v^2\rangle\) yields
   \[
    d_k^{\rm out} = -\frac{9}{2^{2k+4}}[z^{2k+4}]\left(\frac{z}{\sin z} - \cos z\right)^2, \qquad
    [z^{2m}]\left(\frac{z}{\sin z} - \cos z\right)^2 = (2m+1)\frac{2\zeta(2m)}{\pi^{2m}} + (-1)^m\frac{2^{2m-1}}{(2m)!} \quad (m = k+2). \tag{H7}
   \]
   For \(m = 3\) (\(k = 1\)) the bracket equals \(-4/135\), giving \(d_1^{\rm out} = 1/240\); even \(m \ge 4\) give strictly positive brackets, and odd \(m \ge 5\) satisfy \(2(2m+1)/\pi^{2m} > 2^{2m-1}/(2m)!\), so \(d_k^{\rm out} \ne 0\) for every \(k \ge 1\). Evaluating the constant profile via \(2\tan(s/2) - s = \frac{s^3}{12} + \frac{s^5}{120} + O(s^7)\) gives \(F_0^{\rm out} = 1/12\) and
   \[
    F_1^{\rm out} = \frac{1}{240}\left\langle (U')^2 + 2 e^{2U}\right\rangle. \tag{H8}
   \]
