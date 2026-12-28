# Nonlinear recognition of an ellipse from a single formal action

We treat the separate inner and outer-length questions of [PC-8134](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8134). The data are **only formal coefficients**. No actual periodic length, caustic, marked function on an interval or continuity of an isospectral path is assumed.

## 1. The result

Let \(H(\theta)=(a^2\cos^2\theta+b^2\sin^2\theta)^{1/2}\) with \(a>b>0\). Let \(B\) denote either the formal negative inscribed perimeter per step or the formal positive circumscribed perimeter per step, at rotation number zero.

**Theorem.** For each fixed \(H\) there exists a neighborhood of \(H\) in \(H^8(\mathbb T)\) such that every smooth support function \(h\) of positive curvature in that neighborhood satisfying
\[
                              B(h)=B(H)                         \tag{1}
\]
is the support function of a Euclidean copy of the given ellipse. The equality is coefficientwise in just the chosen model. The neighborhood can be taken in Hausdorff distance by the compactness argument in the companion [round case](ROUND-8134.md).

The estimates in §§2–7 are uniform at fixed larger semiaxis when the eccentricity tends to zero. We use this in the companion paper. A disk itself follows already by strict concavity of the integral of the cube root of the radius of curvature at fixed perimeter.

[The outer calculation](PROOF-8134.md) and [the inner calculation](INNER-8134.md) analyze second variations. They imply local recognition in every prescribed finite-dimensional analytic family. Their qualitative kernel statements alone do not imply the theorem here. A normalized sequence of putative counterexamples in an infinite-dimensional neighborhood could escape to arbitrarily high frequencies. Also the linearized action could become unbounded after division by the **square** of the size of the deformation. We give quantitative estimates for both issues.

We measure a Taylor coefficient of high and varying order. Its quadratic contribution has positive double-pole terms. In the cubic contribution a pole always carries a first-order resonance, even for the inner action with its varying Hessian weight. Extracting this factor is needed to control the error at the chosen order. A separate estimate of the doubly symmetric displacement then gives compactness after normalization.

## 2. Notation and linear estimates

By scaling put \(a=1\), \(b=\sqrt{1-e^2}\) with \(0<e\le e_1<1\). Constants may depend on \(e_1\) and are uniform down to arbitrarily small positive \(e\). We use \(s=2u\) for the step and \(u/\pi\) for the rotation number. All angles have period \(2\pi\), with normalized integrals. At \(H\) write \(y(x,s)\) for the angle parametrizations of the two calculations, in the outer case \(y(x,s)=\Theta(x)\). In the inner case the angle is that of the normal to a chord as in (18) of the inner calculation. The impact coordinate can be fixed so that the angle for the edge between phases \(x,x+s\) uses the impact at \(x+s/2\). Put \(y_0(x)=y(x,0)\). All reference coordinates and their inverses are analytic on uniform small strips in \(x,s\). This follows from the displayed Jacobi coordinate formulas in the two calculations by analytic inversion at the grazing end. Their real derivatives in angle are bounded above and below there. At \(e=0\) the coordinates are translations.

Put \(v=h-H,\ w=v\circ y_0,\ \epsilon=\|w\|_{H^8}\). Use the support-linear generating functions \(L_h\) of the two calculations. Let
\[
 W=-(L_H)_{12}(y,y_+) y_x y_{x,+},\quad
 c=\langle W^{-1}\rangle^{-1},\qquad
 V=L_v(y,y_+),\qquad D_n(u)=\tfrac12 e^{-\mathrm i n u} V_n(2u),
\]
where \(+\) indicates shift by \(s\), and subscripts \(n\) indicate Fourier coefficients in \(x\). The function \(c\) is analytic with a simple zero at zero. The formula for \(D_n\) here agrees with the inner one. In the outer calculation it equals \(\cos(nu)D_n^{\rm out}+\sin(nu)E_n^{\rm out}\) in that paper's notation. Thus its modulus agrees at each resonance \(nu\in\pi\mathbb Z\).

Complete the high rows \(z_n=D_n(\pi/|n|)/(\pi/|n|)\) for \(|n|\ge n_0\) to an invertible linear map \(w\mapsto z\) by the completions of the two calculations. In the outer case our high rows already have the opposite sign to the high rows of that calculation because \(\cos(n\pi/|n|)=-1\). In the inner case the input of that calculation is \(w/\ell\) in the reference coordinate, a fixed analytic multiplier and its inverse. We will use
\[
            |z_n|\le C\sum_m e^{-\sigma|n-m|}|w_m|,\qquad
            |w_n|\le C\sum_m e^{-\sigma|n-m|}|z_m|.             \tag{2}
\]
In operator notation both matrices have these entrywise bounds. The cutoff \(n_0\) may be increased arbitrarily with the low rows filled as in those calculations. Indeed the high rows are a perturbation of a nonvanishing analytic multiplier by entries \(O((1+|n|)^{-1}e^{-\sigma|n-m|})\). This follows for the outer model from (7) and for the inner model from (21) there. The weighted matrix-norm Neumann series is uniform, including for complex \(e\) near zero after taking the analytic even extensions of the Jacobi formulas. The maps preserve the splitting into even and odd functions and the splitting under translation by \(\pi\), because the angle changes and multipliers in the formulas respect these symmetries. In particular (2) holds for the even, \(\pi\)-periodic projections on both sides.

Fix a small constant \(\rho>0\) and take \(n_0\) so large that \(\pi/n_0<\rho/2\). For large integers \(N\) put
\[
 X_N=\sum_n(1+|n|)^{2N}|z_n|^2+
       \sum_{n\ne0}\ \sum_{\substack{t=\pi p/|n|,\ p\ge1\\
                               t\le\rho,\ |n|t\le N}}
                              \frac{|D_n(t)|^2}{t^{2N+2}}.       \tag{3}
\]
On the real step interval \(|u|\le2\rho\), \(|D_n(u)/u|\le C\epsilon(1+|n|)^{-4}\) by the explicit first variation and integration by parts. Thus the sum of the same base weights \(|D_n(t)/t|^2\) without powers of \(t^{-1}\) is \(O(\epsilon^2)\), even with all resonances up to \(2\rho\). The first sum in (3) and (2) give
\[
 \|w\|_{H^N}\le C^N\left(\sqrt{X_N}+N^N\epsilon\right),\qquad
 \|w_{|n|>N^2}\|_{H^N}\le C^N\left(\sqrt{X_N}+\epsilon\right).   \tag{4}
\]
Here and below use weights \(1+|n|\) in Sobolev norms. For the second estimate, in the convolution split at \(|m|=|n|/2\). On the part below it the exponential tail absorbs the weight since \(|n|>N^2\). The other part costs at most \(2^N\) by Young's inequality. This estimate also holds with \(c_*N^2\) in the cutoff for any fixed \(c_*>0\).

We recall the exact consequence of the quadratic calculations. Write
\[
                 \mathcal Q=-c D^2 B(H)[v,v],
                         \qquad Q_N=[u^{2N}]\mathcal Q .
\]
For sufficiently large \(N\),
\[
 \begin{split}
      X_N&\le C^N(|Q_N|+\epsilon^2),\\
      |Q_j|&\le C^j\left(\epsilon^2+
                       \epsilon^{\,2-2j/N} X_N^{\,j/N}\right)
                                   \quad(1\le j\le N/3).       \tag{5}
 \end{split}
\]
To check this, use (10), (14) of the outer calculation and (20) of the inner calculation with \(s=2u\). In the inner case the terms outside the differentiated cotangent sum have a holomorphic bound \(C\epsilon^2\) on a fixed disk, by (21) and the fixed impact parameter. For \(Q_j\) the double-pole sum counts resonances with \(|t|<r_{n,j}\), where the radii may be chosen between \(\min(\rho,j/|n|)\) and twice that number. The terms in the sum are \((2j+1)|D_n(t)|^2/t^{2j+2}\) and are nonnegative, with the same squared modulus under changing both signs of the frequency and the argument. Radii may always be chosen off the real poles. The error is bounded by
\[
       C^j\epsilon^2+(C/j)^{2j}\sum_n(1+|n|)^{2j}|z_n|^2
\]
by (2) and (14) there. The sum at \(j=N\) contains the second sum of (3), and its first resonances control the first sum up to a factor \(C^N\) and finitely many low rows. The error with \(N^{-2N}\) can be absorbed. For \(j\le N/3\) every counted resonance with \(t\le\rho\) appears in (3), since \(|n|t\le2j\). The rest costs \(C^j\epsilon^2\). Hölder interpolation with the base weights proves the upper estimate, increasing \(C\) for finitely many low orders. Negative resonances have identical magnitudes here by the symmetric midpoint formulas.

## 3. A uniform bound for the nonlinear coefficients

Write
\[
             B(H+v)=B(H)+DB(H)v+\sum_{m\ge2}\mathcal B_m(v)
\]
as a Taylor expansion in the displacement, taken separately at each step order. We justify this expansion below. For each \(m\ge2\) the coefficient of order \(2j\) of \(c\mathcal B_m\), written as a sum over the Fourier indices \(n_1,\ldots,n_m\) of the factors \(w_{n_i}\), has summands bounded by
\[
 C^{m+2j} e^{-\sigma_1|\sum n_i|}
    (2j+\textstyle\sum |n_i|)^{2j-4}
                            \prod_{i=1}^m (1+|n_i|)^2 |w_{n_i}|,
                      \qquad j\ge2 .                            \tag{6}
\]
The bound allows an ordered multilinear expansion. Symmetrizing over the factors does not increase it. The coefficients with \(j<2\) vanish for \(m\ge2\).

Here is a derivation that keeps the growth in \(j\) explicit. Work in the fixed coordinate \(x\) given by \(y_0\). Remove the perimeter primitive from \(L_h\), with its respective sign, and call the resulting increment \(D_h(x,x+d)\). It is linear in the support. It vanishes cubically in \(d\) by the two action formulas. Its cubic coefficient at \(H\) is a positive constant \(A\), since \(y_0\) is the normalized grazing coordinate. For an input Fourier mode \(v_n(\theta)=\exp(\mathrm i n y_0^{-1}(\theta))\), write
\[
 \frac{\partial_d D_{v_n}(x,x+d)}{d^2}
                         =\exp(\mathrm i n x)\,U_n(x,d).
\]
On a fixed small complex strip in \(x\) and disk in \(d\),
\[
                   |U_n(x,d)|\le C(1+|n|)^2 e^{C |n||d|}.        \tag{7}
\]
Indeed the derivative is a sum of bounded analytic factors times values of the mode at the two endpoints and possibly at their angular midpoint, and a term with its angular derivative multiplied by \(O(d)\). The constant and linear orders cancel. For \(|d|\le(1+|n|)^{-1}\) use Taylor's formula or Cauchy estimates at that scale after factoring out \(\exp(\mathrm i n x)\). For larger \(|d|\) divide the direct bound \(C(1+|n d|)e^{C|n||d|}\) by \(|d|^2\). The same estimate at \(n=0\) with a changed constant holds for the reference input \(H\).

For a mean-one density \(a_*(x)\) in this coordinate, let the forward displacement \(d\) satisfy
\(s=d\int_0^1 a_*(x+t d)\,dt\).
The mean action after removal of the perimeter and division by \(s^3\) is \(\langle a_* D_h(x,x+d)\rangle/s^3\). The coefficient at order \(l\) in \(s\) is, by formal Lagrange inversion,
\[
 \frac{1}{l+3}\left\langle a_*(x)[z^l]
      \frac{\partial_z D_h(x,x+z)}{z^2}
             \left(\int_0^1 a_*(x+t z)\,dt\right)^{-l-3}
                                  \right\rangle .              \tag{8}
\]
This density parametrization is equivalent to the stationary lifts of the two calculations, as in [the density proof](HIERARCHY-10300.md). Indeed the density is the derivative of the inverse lift, determining the lift up to irrelevant input translation. At the reference, the order-zero expression is \(A\langle a_*^{-2}\rangle\), so the projected Euler derivative linearized at \(a_*=1\) is multiplication by \(6A\) on mean-zero functions. For \(H+\lambda v\) the stationary density at step zero is the normalized cube root of the cubic coefficient of \(D_{H+\lambda v}\). It and the inverse projected Hessian there are analytic for \(|\lambda|\epsilon\) sufficiently small, uniformly in the desired step order. For the inverse, divide by the nonvanishing pointwise multiplier and use a scalar to impose mean zero. The multiplier and its reciprocal are uniformly close to constants. All higher step coefficients are determined by this same inverse and finitely many differentiations and products. This proves convergence of each displacement expansion at \(\lambda=1\) for small \(\epsilon\), with no requirement of convergence in \(s\).

For the joint coefficients expand (8) in \(a_*-1\), and also its projected Euler derivative. Varying a shifted density and transferring the shift by translation of \(x\) only replaces argument shifts by others of size at most \(2|z|\). The projection may introduce a new average. A term of degree \(k\) in \(a_*-1\) at step order \(l\) has numerical factors and number of choices bounded by \(C^{k+l+1}\), by the binomial expansion and the choice of the varied factor. There is at most one displacement mode at each such operation. Recursively substitute the projected equation solved with the constant inverse \(1/(6A)\), omitting its linear term at zero and its vanishing constant at zero. In the resulting ordered trees, every leaf and every unary vertex apart from the final action root carries positive step order or a displacement. There are \(O(m+l+1)\) vertices, since branching vertices are bounded by the number of leaves. The total count with assigned step orders and displacement positions is at most \(C^{m+l+1}\), by the count of ordered rooted trees and weak compositions of \(l\).

For explicit control of each tree, let \(l_i\) be the orders of its coefficient extractions, with sum \(l\). Put \(X=\sum |n_i|\) over its displacement inputs. Use a separate small Cauchy circle at each positive \(l_i\) of radius \(\alpha l_i/(1+l+X)\), and evaluation at zero for the other vertices. Here \(\alpha>0\) is a sufficiently small fixed number. Every argument is a base angle plus a sum of shifts along a tree path, of total size at most \(2\alpha l/(1+l+X)\). Thus by (7) the exponentials in the shifts cost at most \(e^{C l}\). Move all base integration angles by the same small imaginary amount with sign chosen to obtain \(e^{-\sigma_1|\sum n_i|}\) from the factored modes. This is legitimate by periodicity and the fixed analytic strip, including for averages from projections. All coefficient extractions together cost at most \((C(1+l+X))^l\). In \(c\mathcal B_m\) we have \(l\le 2j-4\) because of the extracted \(s^3\) and the simple zero of \(c\). Multiplication by its analytic coefficients and \(s=2u\) preserve (6). The calculation for smooth \(w\) follows by truncation at each fixed multilinear and step order.

## 4. Choosing the order and separating the cubic term

Take \(N\) to be the largest integer with \(\epsilon N^N\le1\), for \(0<\epsilon\) small. In particular
\[
                 N^N\le\epsilon^{-1}<(N+1)^{N+1}
                                         \le C N\,N^N .       \tag{9}
\]
The following bounds follow from (6) for \(2\le j\le N\) and \(m_0=3,4\),
\[
 \sum_{m\ge m_0}|[u^{2j}]c\mathcal B_m|
       \le C^j\epsilon^{m_0-2}
                   \left(\|w\|_{H^j}^2+j^{2j}\epsilon^2\right). \tag{10}
\]
To see this, when the total absolute frequency \(X\) is \(O(j)\), use the second term and the summable weights \((1+|n|)^2|w_n|\). If \(|\sum n_i|>X/2\), the exponential in (6) gives the same estimate by maximization over \(X\). Otherwise for \(X\ge j\) the two largest frequencies in magnitude are each at least \(X/(4m)\). Charge the power \(2j-4\) to these two factors, with exponents \(j-2\) each, at cost \((Cm)^{2j}\). Sum those two factors in \(\ell^2\) using the exponential convolution in their signed sum, and the others in \(\ell^1\). The choice of the two positions costs at most \(m^2\). The remaining sum of \(C^m m^{2j+2}\epsilon^{m-m_0}\) is at most \(C_1^j\) by (9), since the successive ratios for \(m\ge m_0\) tend uniformly to zero with \(\epsilon\).

By (4), (9) and (10), the terms of degree at least four at \(j=N\) are bounded by
\[
                         C^N(\epsilon^2 X_N+\epsilon^2).       \tag{11}
\]
At degree three we may first replace \(w\) by its truncation \(w^L\) to \(|n|\le N^2\), at cost
\[
                           C^N\epsilon(X_N+\epsilon^2).        \tag{12}
\]
In the omitted portion \(X>N^2\). If the signed sum exceeds \(X/2\) in magnitude, the exponential in (6) absorbs the entire power. In the remaining case, both charged factors have indices at least \(N^2/12\) and use the second argument of (4).

We shall prove the refined estimate
\[
          |[u^{2N}]c\mathcal B_3(v)|
                  \le o(1) X_N + C^N\epsilon^2,                \tag{13}
\]
where the small coefficient here can be taken \(C_1^N\epsilon+\exp(-M N)\) for any prescribed fixed \(M>0\), changing \(C\) in the second term. A direct application of (10) at this order loses a factor of \(\epsilon^{-1}\).

## 5. Factoring a resonance at every cubic pole

Use the truncated displacement in this section, still computing \(X_N\) from the original displacement. Write the action on lifts \(y(x+f(x),s)\) as \(\mathcal A(f)+\lambda\mathcal P(f)\), where \(\mathcal P\) is the term from the truncated support displacement. The mean of \(f\) is zero. Let \(\zeta\) be its formal derivative in \(\lambda\) at zero, given by the linearized stationary equation. Then
\[
        \mathcal B_3(v^L)=
             \tfrac16\mathcal A'''(0)[\zeta,\zeta,\zeta]
                +\tfrac12\mathcal P''(0)[\zeta,\zeta].         \tag{14}
\]
Terms with the second derivative of the solution cancel by the linearized equation. The parametrization and the mean normalization here are immaterial to the stationary value. At \(s=0\) the normalized Euler equation has invertible mean-zero linearization in both coordinates.

To display \(\zeta\), let \(b_0=y_s/y_x\), \(\Delta f=f_+-f,\ \Delta^* f=f_--f\), and now compute \(V,J\) with the truncated displacement, where \(J=(L_{v^L})_2(y,y_+)y_{x,+}\). Set
\[
       A_0=0,\qquad A_n=\frac{\mathrm i n V_n}{e^{-\mathrm i n s}-1}
                 \quad(n\ne0),\qquad \alpha=\langle V_s\rangle .
\]
The calculations in §3 of the inner paper apply also to the outer case, where \(b_0=0\). They give
\[
     \Delta^* A=V_x,\qquad W(1+\Delta b_0)=c,\qquad
     V_s=b_0 V_x+(1+\Delta b_0)J,\quad
     W\Delta\zeta=-A-J+\alpha .
\]
In particular
\[
       c\zeta=-\Delta^{-1}(A+V_s-\alpha)
                  -\Pi_0^\perp[b_0(A_--\alpha)],               \tag{15}
\]
where the inverse has zero mean and \(\Pi_0^\perp\) removes the mean. Indeed \((\Delta b_0) A-b_0 V_x=\Delta(b_0 A_-)\). This cancellation matters in the inner model.

For a nonzero frequency \(n\), near \(s_0=2\pi p/|n|\ne0\), put \(h=s-s_0\). Then
\[
       A_n=-V_n(s_0)/h - V_n'(s_0)
                    -\tfrac12\mathrm i n V_n(s_0)+O(h).
\]
In (15) the \(V_n'\) term therefore cancels before division by \(\exp(\mathrm i n s)-1\). Every negative Laurent coefficient at that pole of an individual term of (15) is proportional to \(V_n(s_0)\). This holds also for the second term, which uses \(A_-\) without a further division. The factor \(c\) has no other zeros on the chosen small disk. In particular a vanishing first resonance cannot generate an independent pole by differentiation in \(s\).

We give the summation estimates for (14) in detail. Expand each factor in Fourier modes before extracting its step coefficient. The derivatives of \(\mathcal A,\mathcal P\) in \(f\) use only the values of the variations at \(x,x+s\), since \(f\) enters only through these arguments. Each summand therefore has three displacement indices, one from each linear factor. In (15) this means the index of \(V\) or \(V_s\) before multiplication by any reference coefficients. For \(\mathcal P''\) it means the Fourier index of its coefficient as a function of \(x\), linear in \(v^L\). All remaining Fourier indices are from analytic reference factors, including \(b_0\) and the coefficients of \(\mathcal A'''\). There are a bounded number of indices in any summand. Their signed sum is zero by averaging. The scalar \(\alpha\) uses index zero. Mean removal can instead be enforced simply by omitting zero output frequencies of \(\zeta\). The only divisors other than powers of \(c\) are \(e^{\pm\mathrm i n s}-1\) at the indicated input frequencies. The total order of each pole away from zero is at most six.

Here and in what follows let \(K\ge1\) be one plus the largest absolute index in a summand. We use three elementary Fourier bounds.

1. On complex steps in a sufficiently small fixed disk, each analytic reference coefficient of index \(l\) has bound \(C e^{-\sigma_2|l|}\). Each linear coefficient of index \(n\), prior to division, has bound
\[
     C(1+|n|)^C e^{C|n||u|}\epsilon .
\]
For \(|n|\ge C_2 N^2\) it has bound \(C e^{-\sigma_2 |n|}\epsilon\), after decreasing the step disk and increasing \(C_2\). To see these assertions, each occurrence of a mode \(w_m\) in such a coefficient is a finite sum of bounded analytic multipliers times powers of \(m\) of degree at most two and \(\exp(\mathrm i m X(x,s))\), where \(X(x,0)=x\). Indeed the support is evaluated at the angular endpoints or the angular midpoint, in the fixed \(y_0\) coordinate. For real \(x\), \(|\Im X|\le C |u|\). Shifting the \(x\) contour by a fixed imaginary amount gives an extra bound \(C e^{-\sigma_2 \max(|m|,|n|)}\) when \(|m|,|n|\) differ by a sufficiently large factor, for small steps. This follows from \(X=x+O(s)\) uniformly on the strip, shifting with the sign of \(m-n\). Comparable indices give the asserted bound directly by summing the absolutely summable input weights. Any explicit shift of a Fourier factor by \(s\) costs at most \(e^{2|n||u|}\). Arbitrary fixed derivatives in \(u\) used here cost at most fixed polynomial factors in the input modes and obey the same bounds with increased polynomial powers, since the input norm has eight derivatives or, for higher derivatives, may use the truncation at \(N^2\).

2. At real steps, through the fixed finite derivative orders needed for Laurent coefficients, each such linear factor of index \(n\) has the bound
\[
            (1+K+N)^C \epsilon .
\]
It also has the bound
\[
        (1+|n|)^N |\text{linear factor}|
            \le C^N(1+K+N)^C\left(\sqrt{X_N}+N^N\epsilon\right).
                                                                  \tag{16}
\]
For comparable indices use (4) and Cauchy–Schwarz, paying a fixed polynomial for the number of truncated modes. For separated indices the exponential absorbs the weight at cost \((CN)^N\). Analytic reference factors retain exponential decay at real steps, including the fixed derivative orders.

3. At any resonance \(u=t\) in (3) assigned to an index \(|n|\le C_2 N^2\), its particular pole factor satisfies
\[
             |t|^{-N}|V_n^L(2t)|
                              \le C^N(1+N)^C(\sqrt{X_N}+\epsilon).
                                                                  \tag{17}
\]
For the original input this follows immediately from (3) and the definition of \(D_n\). For the removed tail, at each such \(n\) use the second bound of (4). For modes \(|m|\ge c|n|\) the factor \(|t|^{-N}\le (|n|/\pi)^N\) is transferred to \((1+|m|)^N\) at cost \(C^N\). In this estimate \(V_n\) itself uses no derivatives of the input, so the remaining sum over comparable modes costs at most a fixed polynomial. For \(|m|\gg |n|\) use the contour bound also to sum over the tail. For \(|m|< c|n|\) from the removed tail, \(|n|\gtrsim N^2\) and the exponential in \(|n|\) absorbs the weight. This proves (17), including the conjugate signs of the resonance. The midpoint Fourier formula gives the same magnitude after sign reversal in the step.

For \(K>C_2 N^2+2\), one factor has the exponential decay of item 1. On a circle of radius \(\alpha/K\) in \(u\), for fixed small \(\alpha\), all reciprocal divisors are bounded by a power of \(K\), and no nonzero pole is enclosed. The coefficient bound for these terms is therefore
\[
                  C^N \epsilon^3
                          \sum_{K>C_2N^2} K^{2N+C}e^{-\sigma_3 K}
                                    \le C^N\epsilon^3
\]
for some \(\sigma_3>0\), counting also the polynomial number of indices at each \(K\). This argument justifies absolute coefficientwise summation. No common domain near zero free of all the poles is required.

It remains to take the coefficients for the finitely many tuples with \(K\le C_2N^2+2\), adjusting \(C_2\) by a fixed factor in (17). Use a circle in \(u\) of radius between
\(\min(\rho/4,N/(4K))\) and twice this number. The circle can be kept at distance at least \(c K^{-4}\) from all nonzero poles of the tuple. Indeed the interval of radii has length \(\gtrsim K^{-1}\) and there are \(O(K)\) poles. All divisors on the circle have inverses bounded by fixed powers of \(1+K\), using \(|\sin(x+\mathrm i y)|^2=\sin^2x+\sinh^2 y\). Each enclosed nonzero pole is counted in (3) for the associated index.

The coefficient bound from the contour, before summation, is at most
\[
              C^N(1+N)^C \epsilon^3\max(1,K/N)^{2N}.
\]
For \(K\le N\) this suffices. Otherwise transfer one of the two powers \(K^N\) to a factor of maximal frequency, using (16). Indeed (16) on this contour still holds up to a factor \(C^N\). In item 1 comparable frequencies cost at most \(e^{C K|u|}\le e^{C N}\), and the separated-frequency estimate is unchanged. If the maximal frequency belongs to a reference factor, its exponential decay absorbs \(K^N\) at cost \((CN)^N\). Thus all the boundary terms together cost at most
\[
 C^N\left[\epsilon^3+
     \epsilon^2 \left(\sqrt{X_N}+N^N\epsilon\right)
                             \max_{K\le C_2N^2+2}(K/N^2)^N\right].
\]
The maximum is bounded by \(C^N\).

Now evaluate the residues of the integrands for the coefficient of \(u^{2N}\) at the enclosed nonzero poles. At \(u=t\), at least one Laurent factor must have negative order. Choose one and denote its resonance index by \(n\). By (15) its contribution carries \(V_n^L(2t)\). Fixed-order Taylor coefficients of all other factors there, after extracting any poles, have at most polynomial losses in \(N\) besides the bounds of item 2. Indeed the nonzero divisors at that rational step have size at least \(c/K\), vanishing divisors have simple zeros, and \(|t|\ge c/K\). Only bounded orders are needed. Differentiating \(u^{-2N-1}\) accordingly costs a polynomial times \(|t|^{-2N}\).

Use (17) for one power \(|t|^{-N}\). For the other, a remaining frequency in the signed sum must have size at least \(c|n|\), since the number of terms in that sum is bounded. If it is another displacement frequency, use (16) there and the unweighted estimate for the third displacement. If it is a reference frequency, use exponential decay and the two remaining unweighted estimates. These arguments also apply if the chosen singular term came from the product with \(b_0\) in (15), since that multiplier has its own reference frequency in the signed sum. The total over the polynomially many tuples and poles is at most
\[
         C^N\epsilon\left(\sqrt{X_N}+\epsilon\right)
                              \left(\sqrt{X_N}+N^N\epsilon\right).
\]
Thus by (9), (12) and the boundary estimate the cubic contribution is bounded by
\[
                C^N\left(\epsilon X_N+
                              \epsilon\sqrt{X_N}+\epsilon^2\right).
\]
Young's inequality with a coefficient \(\exp(-MN)\) on \(X_N\) in the middle term proves (13).

## 6. Recovering the symmetric part at the moving order

We introduce the precise norm \(Y\) used for this purpose. In both cases it measures only the part invariant under both axis reflections. Use a real profile \(f\), its even, \(\pi\)-periodic projection \(f^+\), and weights \(d_m^*>0\), putting
\[
               Y^2=\sum_{m\ge0}(d_m^*)^2 |f^+_{2m}|^2 .        \tag{18}
\]
We will use \(Y\le C\epsilon\), a uniform analytic bound \(CY\) for the first variation on a fixed complex step disk, and the tail estimate
\[
 \left(\sum_{m\ge L}(d_m^*)^2 |f^+_{2m}|^2\right)^{1/2}
       \le C e^{-\sigma_4 L}Y+
              C\left(\sum_{|n|\ge c_4 L}|z_n|^2\right)^{1/2}.  \tag{19}
\]
Replacing the last sum by the respective projected sum also works.

For the outer model use \(f=w\), \(d_m^*=e^{\alpha m}d_{2m}\), with \(\alpha>0\) small enough that \(Q e^\alpha\) is bounded strictly below one throughout the allowed eccentricities. Here \(e^{\alpha m}\) denotes the exponential. The weights have bounded supremum and \(d_k^*\le C d_m^*\) for \(k\ge m\). By (6) of the outer calculation the normalized first variation is
\[
      \mathcal L(u)=DB(H)v/(2g(u))=\sum_{m\in\mathbb Z}
                                     d_{2m} f_{-2m}\cos(2mu).
\]
It is bounded by \(CY\) on the whole strip \(|\Im u|\le\alpha/4\).

For the inner model use the impact coordinates \(\varphi,t=\xi_e(\varphi)\) of the inner paper, so \(w(t)=v(m(\varphi))\). Let \(\psi\) be the increasing angle with
\[
      \sin\psi=b\sin\varphi/\ell(\varphi),\qquad
      \cos\psi=\cos\varphi/\ell(\varphi),\qquad
      f(\psi)\,d\psi=\frac{w(t)}{\ell(\varphi)}\,dt .
\]
Here \(\ell^2=1-e^2\sin^2\varphi\). In (21) of the inner calculation write \(k^2=e^2/(1-\lambda)\) and
\(\tau=\lambda/[b^2(1-\lambda)]\). Then
\[
 \mathcal L(\tau)=-\frac{K(k)}{2\sqrt\lambda\,K(e)} DB(H)v
       =\left\langle f(\psi)(1-e^2\tau\sin^2\psi)^{-1/2}
                                                        \right\rangle_\psi.
                                                                  \tag{20}
\]
The analytic variable \(\tau\) is a uniform local coordinate in \(u^2\), with derivative at zero bounded above and below by positive constants, since \(u=\pi F(\arcsin(\sqrt\lambda/b),k)/(2K(k))\). Take \(d_m^*=(e^2/4)^m\). The Taylor coefficient of degree \(j\) in (20) is
\[
           A_j e^{2j}\langle f\sin^{2j}\psi\rangle,\qquad
                         A_j=4^{-j}\binom{2j}{j}.
\]
Here and in these inner weights \(e\) is eccentricity. The trigonometric polynomial in the average has sum of absolute Fourier coefficients one and only the modes \(0,\pm2,\ldots,\pm2j\). Hence the coefficient is bounded by \(4^j Y\). Conversely, writing \(\cos(2m\psi)\) as a Chebyshev polynomial in \(1-2\sin^2\psi\) yields
\[
              d_m^* |f^+_{2m}|
                       \le C^{m+1}\max_{j\le m}|[\tau^j]\mathcal L|.
                                                                  \tag{21}
\]
Indeed the sums of polynomial coefficient magnitudes grow at most exponentially by the three-term recurrence, and \(1/A_j\le2j+1\). No inverse power of eccentricity is lost in (21).

To check (19), the map from \(z\) to \(f\) is bounded on \(L^2\) by (2) and, in the inner case, a fixed analytic change of angle with analytic weight. Its entries are exponentially small when \(|m_{\rm out}|\ge C_4(1+|n_{\rm in}|)\). For the change of angle this follows by moving the integration contour a fixed imaginary distance, exactly as in item 1 of §5. The same assertion for the composition follows by splitting the intermediate frequency according to (2). The operators respect the two projections, since the changes of angle commute with the corresponding reflections. Thus
\[
 \|f^+_{|n|\ge2L}\|_2
       \le C \|z_{|n|\ge c_4 L}\|_2+C e^{-\sigma_4 L}\|f^+\|_2.
\]
We used also the bounded inverse, on this projection. Absorb the high portion of the last term to the left. Multiply by \(\sup_{m\ge L}d_m^*\), bounded by a constant times the minimum weight below \(L\), to get (19).

### Closing the estimates

Using the coefficient equality (1), (5), (11), (13) and the analytic first variation estimate, we have
\[
                            X_N\le C^N(Y+\epsilon^2).          \tag{22}
\]
Here choose the arbitrary exponential in (13) small enough to absorb even after the factor \(C^N\) in (5). The other multiples \(C^N\epsilon\) are small by (9).

We claim
\[
                            Y\le C^N\epsilon^2.                \tag{23}
\]
Suppose on the contrary \(Y\ge e^{A N}\epsilon^2\) for a sufficiently large fixed \(A\) to be chosen. Set \(R=(Y+\epsilon^2)/\epsilon^2\). For \(j\le N/4\), (5), (22) and (10) give
\[
            |[u^{2j}]c DB(H)v|
                           \le C^N \epsilon^2 R^{1/4}.         \tag{24}
\]
Indeed the quadratic bound is immediate. For the terms of degree at least three, (2), Hölder interpolation in \(z\), and (22) give
\[
      \|w\|_{H^j}^2\le C^N\epsilon^2(R^{j/N}+j^{2j}).
\]
The extra factor \(\epsilon\) in (10) absorbs \(j^{2j}\) by (9). All constants here are independent of \(A\). Dividing by the two simple zeros in the analytic normalization of \(\mathcal L\), and using the uniform local inverse in (20) for the inner case, gives the same bound with \(C\) enlarged for at least the first \(\lfloor N/10\rfloor\) Taylor coefficients of \(\mathcal L\) in \(u^2\) or \(\tau\). Indeed composition and multiplication by fixed analytic germs cost at most an exponential in the order by Cauchy estimates. The variation is odd before the normalization. The \(j=0\) coefficient of the product in (24) vanishes.

Relative to \(Y\), these bounds are \(O(C^N\exp(-3AN/4))\). In the inner case (21) now shows that the part of (18) for \(m<\eta N\), with any fixed sufficiently small \(\eta>0\), has norm \(o(Y)\) on choosing \(A\) large. In the outer case the strip bound and the small Taylor coefficients show \(|\mathcal L|\le C Y e^{-cN}\) on a small disk about zero. By the three-circles theorem on finitely many overlapping disks in the strip, the same holds on the real period with a possibly smaller \(c>0\). Explicitly one may use a fixed radius \(r_0\) small enough for disks of radius \(4r_0\) to stay in the strip. A small bound on radius \(r_0\) propagates to radius \(2r_0\) with exponent halved, and thence to the next center displaced by \(r_0\). Taking Fourier coefficients and choosing \(\eta>0\) small enough to absorb \(\exp(\alpha\eta N)\) gives the same \(o(Y)\) assertion in the outer case. The constants determining \(\eta\) can all be fixed once the preliminary lower threshold on \(A\) is met.

On the other hand take \(L=\lfloor\eta N\rfloor\) in (19). The last term is at most
\[
          C(c_4 L)^{-N}\sqrt{X_N}
                 \le C_\eta^N\epsilon\sqrt{Y+\epsilon^2},
\]
by (9) and (22). Taking \(A\) still larger makes this \(o(Y)\) as well. The two parts cannot both be \(o(Y)\), proving (23). In particular
\[
                              X_N\le C^N\epsilon^2.             \tag{25}
\]

## 7. The normalized limit and proof of the theorem

Normalize translations by killing the first support harmonic. Normalize rotations by making the second harmonic real and positive. At a noncircular ellipse its second harmonic is real and strictly positive, since the support is a strictly increasing function of \(\cos(2\theta)\). Thus the normalized supports still tend to \(H\) if the original ones do. Suppose there is a sequence of noncongruent supports tending to \(H\) in \(H^8\) and satisfying (1). Use \(\epsilon,N,w\) separately along the sequence. Then \(\epsilon\to0\) and \(N\to\infty\).

By (25) and Hölder interpolation with \(\|z\|_2\le C\epsilon\), for each fixed integer \(j\) the \(H^j\) norms of \(z/\epsilon\) stay bounded. Equation (2) gives the same assertion for \(w/\epsilon\). Extract a subsequence converging in every fixed smooth norm. The limit \(w_*\) has \(H^8\) norm one. Write \(v_*=w_*\circ y_0^{-1}\). The linearized mean of \(v_*\) vanishes, either by (23) and (9) or by differentiating the coefficient equality at each fixed order. By (25), at every fixed resonance with \(0<t<t_*\) and \(nt\in\pi\mathbb Z\), \(n\ne0\),
\[
                 |D_n(t)|/\epsilon \le t (C t)^N\longrightarrow0 ,
\]
where \(t_*>0\) is chosen sufficiently small independent of the frequency. The order cutoff \(|n|t\le N\) eventually permits each fixed test. Thus all these linear resonances vanish for \(v_*\).

For the outer model this is precisely the input of the [small-interval lemma](OUTER-INTERVAL-8134.md). For the inner model, (21) of [the inner calculation](INNER-8134.md) says that the function \(v_*(m(\varphi))/\ell(\varphi)\) has constant linear orbit sums at all rational rotations in a small open interval. Indeed every nonzero multiple of the reduced denominator has zero Fourier coefficient in the corresponding Jacobi angle. Apply [Huang, Theorem 1.4](https://arxiv.org/pdf/2610.24848) with the angular origin shifted by \(\pi/2\), from \((a\cos\phi,b\sin\phi)\) to \((a\sin\varphi,-b\cos\varphi)\). It gives
\[
          v_*(m(\varphi))\in
           \ell(\varphi)^{-1}
               \operatorname{span}\{1,\cos\varphi,\sin\varphi,
                                           \cos2\varphi,\sin2\varphi\}.
\]
The doubly symmetric part is zero by the vanishing mean in (20)–(21), eliminating the constant and \(\cos2\varphi\) in this numerator. The remaining three terms are precisely the two translations and the rotation, by the formulas for the normal at impact. Huang's linear classification is an external result. It does not require an actual nearby integrable billiard.

In either case \(v_*\) is an infinitesimal isometry. Its first harmonic vanishes, and the imaginary part of its second harmonic vanishes. These conditions exclude the entire isometry space since \(H'\) has a nonzero imaginary second harmonic. This contradicts the norm of \(w_*\), proving the fixed-ellipse theorem.

## 8. Scope

The result uses the full formal sequence of a single model, and arbitrary smooth comparison directions are allowed. None of the estimates assumes an analytic comparison boundary. The proof gives local recognition and the estimates needed for the [round case](ROUND-8134.md). It does not rule out a distant isospectral comparison at an arbitrary fixed eccentricity.
