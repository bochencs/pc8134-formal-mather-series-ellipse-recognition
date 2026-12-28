# Linear rigidity of the outer-length action from a small interval

This supplement to [the outer calculation](PROOF-8134.md) will be used in the [nonlinear argument](LOCAL-8134.md). We use its notation \(H,\Theta,d,K,\kappa,Q,g\), at a fixed noncircular ellipse. Put \(r=\sqrt Q\in(0,1)\). Thus \(d_{2j}=(\pi/K)r^{2|j|}/(1+r^{4|j|})\) and odd coefficients vanish.

**Lemma.** Let \(w=v\circ\Theta\) for a smooth real support displacement. Suppose its linearized mean action vanishes as a formal series and
\[
      \sum_{m\equiv n\ (2)} d_{n-m} w_m
                     \cos((n-m)u)=0
       \quad\text{at }u=\pi p/n,\quad 0<p/n<\eta,              \tag{1}
\]
for some \(\eta>0\) and all positive \(p,n\), without a coprimality restriction. Then \(v\) is an infinitesimal isometry.

The mean condition gives \(w_0=0,\ \Re w_{2j}=0\) by (6)–(8) of the outer calculation. We first use just \(p=1\) to continue a Laurent series up to and across its first circle of singularities, except at finitely many points. All the small rational steps then determine its boundary distribution.

## 1. A recurrence

Set \(a(x)=d(x)w(x)\) and \(B_n=r^{-n}a_n\) for all integer \(n\). The expression in (1) is the \(n\)-th Fourier coefficient of \(a(x)D(x,u)\), where
\[
 D(x,u)=\frac{d(x+u)+d(x-u)}{2d(x)}
       =\frac{d(u)}{1-e^2\operatorname{sn}^2(\kappa u,e)
                                   \operatorname{sn}^2(\kappa x,e)} .
\]
By the zeta identity in §3 of the outer calculation,
\[
 D(x,u)=d(u)+g(u)Z(\kappa u)
         -\frac{g(u)}2\left[Z(\kappa(x+u))-Z(\kappa(x-u))\right].
\]
Since \(Z'=\operatorname{dn}^2-E/K\), [DLMF (22.11.13)](https://dlmf.nist.gov/22.11#E13) gives
\[
             Z(\kappa x)=\frac{2\pi}{K}\sum_{j\ge1}
                        \frac{Q^j}{1-Q^{2j}}\sin(2jx).
\]
Thus the equations at \(p=1\) for all large \(n\) read
\[
 B_n=\gamma(1/n)
         \sum_{l\in2\mathbb Z\setminus\{0\}}
                    \frac{\sin(\pi l/n)}{1-r^{2l}}\,B_{n-l},
 \quad
 \gamma(z)=\frac{\pi g(\pi z)}{K[d(\pi z)+g(\pi z) Z(\kappa\pi z)]}.
                                                                  \tag{2}
\]
The function \(\gamma\) is holomorphic at zero with \(\gamma(0)=0\).

We show \(B_n\) grows at most polynomially for \(n\to+\infty\). For \(n<0\) it decays as \(O(r^{|n|})\) directly. Regard the values \(B_m\) for \(m<N\) as given and (2) as a linear equation for \(n\ge N\). Its known part is bounded. On the space with norm \(\sup_{n\ge N}r^n|B_n|\) the unknown part has norm \(O(1/N)\), since the positive shifts then cost \(r^l\) and the negative shifts cost \(O(r^{|l|})\). In the norm \(\sup_{n\ge N} n^{-A}|B_n|\), the positive shifts have norm bounded by
\[
                     \sup_{n\ge N}\frac{C}{n}
                     \sum_{1\le m<n}(m/n)^A\le \frac C{A+1}.
\]
Choose \(A\) large. For the negative shifts the bound is
\((C/N)\sum_{j\ge1}r^{2j}(1+j/N)^A\), small for large \(N\). We have contractions in both spaces. The polynomially bounded solution belongs to the first space, which already contains the original solution. Uniqueness proves the asserted growth.

The same polynomial growth holds for \(b_n=r^{-n} w_n\) as \(n\to+\infty\). Indeed \(1/d(x)=d(x+\pi/2)/\sqrt{1-e^2}\) by the half-period identity. The coefficients of the reciprocal decay as \(O(r^{|l|})\). After weighting, convolution uses a bounded kernel in positive shifts and an exponentially decaying one in negative shifts. The negative \(b_n\) already decay exponentially.

## 2. Continuation through the boundary circle

Write \(B(\zeta)=\sum_n B_n\zeta^n\), initially on \(r<|\zeta|<1\). Consider the coefficients in \(z\) of
\[
 \sum_{j\ge1}K_j(\zeta)z^j
    =\gamma(z)\sum_{l\in2\mathbb Z\setminus\{0\}}
              \frac{\sin(\pi l z)\zeta^l}{1-r^{2l}}.            \tag{3}
\]
Each \(K_j\) extends holomorphically to \(r^2<|\zeta|<r^{-2}\) away from \(\zeta=\pm1\). On every compact subset of this punctured annulus one has \(|K_j|\le C^j\). To see this, subtract \(\sum_{l>0,\ l\ {\rm even}}\sin(\pi l z)\zeta^l\) inside the last sum. The rest converges normally near \(z=0\) on each compact subset of the whole annulus. The subtracted series is a difference of geometric series with denominators \(1-\zeta^2\exp(\pm2\pi\mathrm i z)\). Apply Cauchy estimates in \(z\).

Use \(\zeta=\exp u\) near any fixed radial segment crossing the unit circle away from \(\pm1\). Choose a starting point \(u_0\) with \(\log r<\Re u_0<0\). On this initial annulus let \(c_{jn}=[\zeta^n](K_j B)\) be Laurent coefficients, and choose fixed radii
\[
             r<R_1<\exp(\Re u_0)<R_2<1.
\]
On the two circles the products \(K_jB\) are bounded by \(C_0^j\) after increasing \(C_0\). Choose a fixed \(N>2C_0\), also large enough for (2). Then
\[
  B(\exp u)=B_{<N}(\exp u)+\sum_{j\ge1}P_j(u),\qquad
         P_j(u)=\sum_{n\ge N} n^{-j} c_{jn} \exp(nu)             \tag{4}
\]
near \(u_0\), where \(B_{<N}\) is the part of its Laurent series below \(N\). Indeed the right-hand coefficient for \(n\ge N\) uses (3) at \(z=1/n\) and equals (2). The expansions converge absolutely near the starting point by the estimate on the outer circle. The term \(B_{<N}\) is holomorphic throughout \(|\zeta|>r\).

Now
\[
 P_j^{(j)}(u)=K_j(\exp u) B(\exp u)-R_j(u),\qquad
 R_j(u)=\sum_{n<N}c_{jn}\exp(nu).
\]
The \(R_j\) extend to \(\exp(\Re u)>R_1\), bounded exponentially in \(j\) on compact sets by the estimate on the inner circle. The initial derivatives satisfy
\[
                       |P_j^{(a)}(u_0)|\le C C_0^j N^{a-j},
                                    \qquad 0\le a<j.
\]
Hence the sum over \(j\) of their Taylor polynomials of degree \(j-1\) converges normally on bounded sets, by summing first over \(j>a\).

Using Taylor's formula with integral remainder in (4) now gives a Volterra equation for \(B(\exp u)\) with kernel
\[
            \sum_{j\ge1}\frac{(u-v)^{j-1}}{(j-1)!}K_j(\exp v).
\]
The known terms include the analogous integrals with \(-R_j\). All these sums are holomorphic on a sufficiently thin convex neighborhood of the chosen radial segment in \(u\), by the factorial denominators. The integral runs from \(u_0\) to \(u\). The Volterra equation has a unique holomorphic solution there. On compact convex subsets, successive integral iterates have bounds \(C^m |u-u_0|^m/m!\) by integration on the segment. This constructs the solution and gives uniqueness, hence continuation of the original series. We have proved that \(B\) continues through every point of the unit circle except possibly \(\pm1\).

Consequently \(W(\zeta)=\sum b_n\zeta^n\) continues through the same arcs meromorphically, with at most simple poles at \(\pm\mathrm i\). Indeed in \(r<|\zeta|<1\) multiply \(B\) by the weighted Laurent series of \(1/d\), with coefficients \(r^{-n}(1/d)_n\). By the half-period identity and the explicit Fourier coefficients, its nonnegative part equals a constant times \(\sum_{j\ge0}(-1)^j\zeta^{2j}\) plus a series with larger radius. Its negative part extends through the circle. This proves the claim.

## 3. The equations at a whole interval

Fix a parity class \(\mathcal P\) of integers. The distribution
\[
                        T(x)=\sum_{m\in\mathcal P} b_m\cos(mx)
\]
is well-defined by the polynomial growth. It vanishes on \(0<x<\pi\eta\). To verify this, at integers \(n\to\infty\) of that parity, (1) after division by a nonzero scalar becomes
\[
        \sum_{m\in\mathcal P}
           \frac{b_m}{1+r^{2(n-m)}}\cos(m\pi p/n)=0,\qquad
                                            0<p/n<\eta .      \tag{5}
\]
Test the corresponding trigonometric sum against a smooth function compactly supported in that interval by the grid sum at \(\pi p/n\) over one period, with weight \(\pi/n\). This gives zero. Terms with \(|m|>3n/2\) have exponentially small total weight by the positive tail factor and the decay of the negative coefficients. For the others the grid pairing differs from the true integral by \(O_L(n^{-L})\) for arbitrary \(L\), uniformly in \(m\), because all aliased test frequencies differ from zero by at least \(n/2\). Polynomial growth permits summation, and the actual integral tends to the distribution pairing. This proves the vanishing.

The distribution \(T\) is the appropriate parity projection of the half sum of boundary values of \(W(\rho e^{\mathrm i x})\) and \(W(\rho e^{-\mathrm i x})\) as \(\rho\uparrow1\). Such limits hold distributionally by the Fourier bounds. By §2 it agrees away from \(0,\pi,\pm\pi/2\) with analytic functions, meromorphic with at most simple poles through \(\pm\pi/2\). Vanishing on the indicated interval propagates across a meromorphic point by the identity theorem, and across the other open semicircle by reflection. Thus \(T\) is supported on those four points. At \(\pm\pi/2\) only delta masses are possible. Indeed multiplication by a local smooth factor with a simple zero removes each simple pole and gives an ordinary smooth boundary value, necessarily zero there as a distribution. For instance multiply by \(e^{\mathrm i x}-e^{\mathrm i x_0}\) at \(x_0\), using the distributional convergence to replace the radial factor by its boundary value. At \(0,\pi\) a distribution supported at a point is a finite linear combination of derivatives of the delta mass.

By evenness and the parity projection, on this class we therefore have
\[
                    b_m+b_{-m}=P_{\mathcal P}(m)+C\cos(m\pi/2),
\]
with an even polynomial \(P_{\mathcal P}\) and a constant \(C\), the last term absent for odd \(m\). If \(P_{\mathcal P}\) has degree \(j>0\), test (5) at \(p=1\) and divide by \(n^{j+1}\). The negative coefficients are negligible, and replacing the smooth cutoff by the indicator \(0<m<n\) costs \(O(n^j)\) before division by exponential localization at \(n\). The limit is half the leading coefficient times \(\int_0^1 t^j\cos(\pi t)\,dt = -\frac{j}{\pi}\int_0^1 t^{j-1}\sin(\pi t)\,dt < 0\), which is strictly negative for every integer \(j\ge1\). This contradiction makes each polynomial constant.

For odd \(m\), the single complex constant determines all the \(w_m\), since \(b_m+b_{-m}=r^{-m}w_m+r^m\overline{w_m}\) and \(r^{-m}\ne r^m\) for \(m\ne0\). For even \(m\), \(w_0=0\) makes \(C\) the negative of the constant polynomial, and \(\Re w_{2j}=0\) leaves at most one real parameter. Thus the kernel has real dimension at most three. Translations and rotation are independent members, by the orbit variation or §§5–6 of the outer calculation. This proves the lemma.


## 4. Compatibility with the frequency and order cutoffs in `LOCAL` §7 and `ROUND` §2 Case 1

We record explicitly how the cutoff hypotheses of `LOCAL-8134.md` §7 and `ROUND-8134.md` §2 Case 1 supply the exact input (1) of the lemma:

1. **Application in `LOCAL-8134.md` §7**: At a fixed noncircular ellipse \(H\), the normalized smooth limit \(v_* = w_* \circ y_0^{-1}\) has vanishing linearized mean action (all formal Taylor coefficients of \(DB(H)v_*\) vanish). For any fixed pair of positive integers \((p, n)\) with \(0 < \pi p/n < t_*\) (no coprimality restriction), set \(t = \pi p/n\). Along the sequence \(N \to \infty\), the order cutoff \(|n|t = \pi p \le N\) holds for every sufficiently large \(N\), so the estimate of `LOCAL-8134.md` §7 yields \(|D_n(\pi p/n)|/\epsilon \le t(Ct)^N \to 0\), hence \(D_n(\pi p/n) = 0\). Since \(w_*\) is real, \(D_{-n}(t) = \overline{D_n(t)} = 0\). Thus \(w_*\) satisfies (1) with \(\eta = t_*/\pi > 0\) for all positive \(p, n\) with \(0 < p/n < \eta\), and the lemma forces \(v_*\) to be an infinitesimal Euclidean motion.
2. **Application in `ROUND-8134.md` §2 Case 1**: Fix a small eccentricity \(e_* > 0\) inside the real-analyticity interval of \(T_e^{-1}\), and restrict to the finite-dimensional space \(\{z : |n| \le n_1\}\). Applying the lemma at \(e_*\) with \(\eta = \rho_0/\pi > 0\) shows that the joint kernel of the linearized mean equations, the translation and imaginary-second-mode gauges, and all resonances with \(0 < \pi p/|n| < \rho_0\) is \(\{0\}\). Because the space is finite-dimensional, a **finite** subset of these linear tests (involving finitely many pairs \((p, n)\) with some finite bound \(p \le p_{\max}\)) already has trivial kernel and hence a nonzero square minor at \(e_*\). Along the Case 1 subsequence \(N/\log(1/e) \to \infty\) (in particular \(N \to \infty\)), once \(N \ge \pi p_{\max}\) every resonance in that fixed finite subset satisfies the order cutoff \(|n|t = \pi p \le N\) and the bound (5) of `ROUND-8134.md` §2.
