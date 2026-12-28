# Global recognition of sufficiently round ellipses by one formal action

Use either the inner or the outer-length billiard separately. The data are equality to every order at zero of the formal Mather action, in the sign convention of the [local paper](LOCAL-8134.md).

**Theorem.** There exists \(e_0>0\) such that every ellipse of eccentricity \(e<e_0\) is determined among **all** smooth positive-curvature tables by the formal expansion in the chosen model, up to a Euclidean isometry. For any fixed ellipse, the neighborhood in the [local theorem](LOCAL-8134.md) can be taken in Hausdorff distance.

This uses no proximity of the comparison table in the global assertion, no symmetry assumption, no equality of actual values of the Mather function, and no data from the other model. The [earlier B-level answer](https://github.com/fykuang02/PC-8134/blob/v1/README.md) obtains near-circle recognition by combining the two models and gives harmonic restrictions separately. Here the proof is independent of that answer. The global assertion at an arbitrary eccentricity remains open.

## 1. Compactness in the two models

Use \(r=h+h''\), \(c_*=\langle r^{1/3}\rangle\), \(dx/d\theta=r^{1/3}/c_*\), and \(U(x)=\log(d\theta/dx)\). Then
\[
      \langle e^U\rangle=1,\quad r=c_*^3 e^{-3U},\qquad
      P/(2\pi c_*^3)=\langle e^{-2U}\rangle.
\]
Here and throughout this section the exponential is written with base \(e\). The coefficient of step \(s\) gives the signed perimeter divided by \(2\pi\), and the next term gives \(c_*\). Write the remaining series after subtracting the linear term and dividing by \(c_*^3s^3\) as \(\sum F_j s^{2j}\). Its leading term is \(1/24\) in the inner and \(1/12\) in the outer case.

For either model we have for \(j\ge1\)
\[
             F_j=d_j\langle |U^{(j)}|^2\rangle+\mathcal R_j,
                                 \qquad d_j\ne0,              \tag{1}
\]
where \(\mathcal R_j\) involves derivatives of orders at most \(j-1\), with total differential degree at most \(2j\), in finite products of integrals of smooth coefficients in \(U\) times differential monomials. For the inner model see the [direct hierarchy calculation](HIERARCHY-8134.md). The first nonconstant coefficients in the two models are
\[
            F_1^{\rm in}=-\langle 8(U')^2+e^{2U}\rangle/1920,
       \qquad F_1^{\rm out}=\langle (U')^2+2 e^{2U}\rangle/240. \tag{2}
\]
The inner formula follows directly from (H6) in [the direct hierarchy module](HIERARCHY-8134.md) (combining $d_1^{\rm in}=-1/240$ with the constant-profile circle expansion; stationarizing the density does not change the first correction since the leading term is stationary at density one).

Here are the outer details. For \(\alpha<\beta\) with \(\beta-\alpha<\pi\), subtract the perimeter primitive from the support action of the [outer calculation](PROOF-8134.md). The result is
\[
  \int_\alpha^\beta r(t)
       \left(\frac{\cos(t-(\alpha+\beta)/2)}
                        {\cos((\beta-\alpha)/2)}-1\right)dt . \tag{3}
\]
This follows by integration by parts against \(r=h+h''\), as the parenthesis vanishes at both endpoints and its second derivative plus itself is \(-1\). On a coordinate interval \([x,x+d]\), write \(t=\theta(x+v)\), so \(r(t)dt=c_*^3 e^{-2U(x+v)}dv\). The leading bracket in (3) is \((t-\alpha)(\beta-t)/2\), with at least two extra angular powers in every later term. This proves exactly the differential-degree property of the chord series used in the density calculation of the inner hierarchy. In the leading bracket constants added to \(U\) cancel between the two angular differences and the weight. Hence the highest differential degree has constant coefficients. The same formal mean, density inversion and integration by parts as in that calculation give the structure in (1). At constant profile, the expansion of \(2\tan(s/2)-s\) gives the \(e^{2U}/120\) term of (2). The order-two linear derivative \(U''\) integrates to zero by constant coefficients.

To find the squared derivative constant at any order, take the support variation \(v=\cos(n\theta)\) at the unit circle. By (9) of the outer calculation, the Hessian of the action is
\[
       -\frac{\langle v^2\rangle}{\sec^2 u\tan u}
       \left(\frac{n\tan u}{\sin(nu)}-\cos(nu)\sec^2u\right)^2,
                                                   \qquad u=s/2 .
\]
Here \(\dot U=(n^2-1)v/3\). Comparing the leading power \(n^{2j+4}\) as in the inner hierarchy yields
\[
         d_j=-\frac9{2^{2j+4}}
             [z^{2j+4}]\big(z/\sin z-\cos z\big)^2 .
\]
For \(m=j+2\) the coefficient in brackets is
\[
         (2m+1)\frac{2\zeta(2m)}{\pi^{2m}}
                           +(-1)^m\frac{2^{2m-1}}{(2m)!}.      \tag{4}
\]
Indeed expand \(z^2\csc^2 z-2z\cot z+\cos^2 z\) using the partial fractions of cotangent. At \(m=3\) this is \(-4/135\), giving \(d_1=1/240\). Even \(m\) give positive numbers. For \(m\ge5\), already \(2(2m+1)/\pi^{2m}>2^{2m-1}/(2m)!\), as checked at \(m=5\) using \(\pi<22/7\) and thereafter by the ratios. Thus there are no vanishing constants.

Suppose the formal data of a sequence of comparison tables agree term by term with those of a convergent sequence of nondegenerate ellipses, possibly tending to a disk. Then \(P,c_*\) and their reciprocals stay bounded, and each fixed \(F_j\) is bounded. Equation (2) bounds \(U'\) in \(L^2\), and \(\langle e^U\rangle=1\) fixes the additive size, giving an \(H^1\) bound. By induction (1) gives all higher Sobolev bounds. In detail, given \(H^{j-1}\), derivatives through order \(j-2\) are bounded in sup norm. For \(j\ge4\), at most two factors of order \(j-1\) occur. Use their \(L^2\) bounds. For \(j=2,3\) there can be at most four or three such factors, respectively. Estimate up to two by \(L^2\), and each additional one by \(C(1+\|U^{(j)}\|_2^{1/2})\) using one-dimensional interpolation. This also bounds products of integrals by using \(L^1\) for isolated factors. The dependence is subquadratic in the highest derivative. This proves the induction.

The inverse coordinate and \(r\) now have uniform smooth bounds, including a positive lower bound for \(r\). After removing translations, \(h+h''=r\) gives smooth precompactness. In a sequence tending to a fixed ellipse in Hausdorff distance every smooth limit is that ellipse. The second assertion of the theorem follows from the fixed-ellipse result. For reference ellipses tending to the unit circle, every comparison limit has \(c_*^3=P/(2\pi)\), so Jensen's strict inequality forces a circle. All centered comparisons therefore tend smoothly to the unit circle.

## 2. A sequence tending to the circle

Assume the global assertion false. Normalize the larger semiaxis to one. There are noncircular reference ellipses \(H=H_e\) with \(e\downarrow0\) and noncongruent tables satisfying the single-model formal equality. Center the comparison supports and rotate them to have real nonnegative second Fourier coefficient, allowing zero. By §1 they tend to the unit circle in every fixed smooth norm. Use \(v,w,\epsilon,N,z,X_N,c,D_n\) exactly as in the local paper. In particular \(c\) denotes the flux function, distinct from \(c_*\) in §1. For the remainder \(e\) denotes eccentricity and we use \(\exp\) for exponentials.

By (25) of the local paper, \(X_N\le C^N\epsilon^2\), uniformly. Extract a subsequence such that \(w/\epsilon\to w_*\) in every fixed smooth norm and \(\|w_*\|_{H^8}=1\). Fix \(n_1\) large enough that
\[
       \|z_{|n|>n_1}\|_2/\epsilon\le 2^{-N}.
\]
Increase \(n_1\) to include all low completion rows. At the circle the map to \(z\) is a nonzero scalar diagonal multiplier up to the harmless high-row signs. Thus \(w_*\) is a trigonometric polynomial of degree at most \(n_1\).

The estimates also imply, for any fixed finite collection of the linearized mean equations, of the support gauges killing translations and the imaginary second mode, and of resonances with \(0<t<\rho_0\) and \(nt\in\pi\mathbb Z\),
\[
           |\text{linear test on }w/\epsilon|\le C_{\rm tests} 2^{-N}.
                                                                  \tag{5}
\]
Here \(\rho_0>0\) is a fixed sufficiently small number. For the resonances use (3) and (25) of the local paper. For each fixed Taylor coefficient of the mean, use (1) there and smooth boundedness of \(w/\epsilon\) at each fixed order, so that the linear term after division by \(\epsilon\) is \(O(\epsilon)\). The gauges are exact. Use (9) there to compare \(\epsilon\) with \(2^{-N}\).

### Case 1. \(N/\log(1/e)\) is unbounded

Pass to a subsequence on which the ratio tends to infinity. The inverse row map \(T_e^{-1}:z\mapsto w\) of (2) in the local paper is analytic in \(e\) on a neighborhood of zero in the exponentially weighted matrix norm used there, after possibly decreasing the exponent. To see this directly, the analytic reference coordinates near \(e=0\) in (7) of the outer and (21) of the inner calculation give the same uniform strip estimates at all high rows for complex \(e\) near zero. For the outer coefficients one may use the angular Fourier integral of the analytic Jacobi function instead of the nome. For the inner high rows the change in phase from its value at step zero is \(O(1/n^2)\) on the strip. Cauchy estimates in \(e\) and the same Neumann series give the claim.

Restrict \(z\) to the finite real space \(|n|\le n_1\). Each linear test in (5) composed with \(T_e^{-1}\) on this space is real analytic in \(e\) through zero. The finite Taylor tests have this property by the formulas at zero, and each fixed rational test follows directly from the analytic angles and the exponential tails of the inverse images. The real formulas at positive \(e\) extend to every point of a fixed small real interval including zero. Only a neighborhood depending on the fixed test is needed for complex continuation.

Take any fixed small \(e_*>0\) in that interval. The joint kernel of all these tests there is zero by the last step of §7 of the local paper. Thus a finite square minor has nonzero determinant at \(e_*\), so by analyticity it is bounded below in magnitude by \(c_1 e^d\) for some finite \(d\) and all small positive \(e\). The inverse of this test matrix costs at most \(C e^{-d}\), with \(e\) the eccentricity.

The omitted high rows have norm \(O(2^{-N})\) after normalization. The tests used here are bounded on \(L^2\), by integration against smooth weights in the linearized mean and fixed rational formulas, and the same is true after applying \(T_e^{-1}\). Thus (5) bounds the normalized low rows by \(C e^{-d}2^{-N}=o(1)\). This contradicts smooth convergence to a nonzero limit.

## 3. Case 2. \(N\le C_0\log(1/e)\)

It remains to handle a sequence satisfying this bound. Then \(e\le\exp(-N/C_0)\). Put \(j_*=\lfloor\sqrt N\rfloor\), and let \(W_N\) be the projection of \(w/\epsilon\) to \(|n|\le n_1\). Write \(\mathcal Q_0(W_N)\) for the circle quadratic expression in the variable \(u\), using \(W_N\) in the fixed grazing coordinate at the circle. We claim, uniformly for \(0\le j\le j_*\), that
\[
   [u^{2j}]\left(\frac{c\,DB(H)v}{\epsilon^2}
                      -\frac12\mathcal Q_0(W_N)\right)
                                         =O(\exp(-c_2 N))       \tag{6}
\]
for some \(c_2>0\).

First, \(\|w/\epsilon\|_{H^{j_*}}\le (C j_*)^{j_*}\) by (2), (25) and interpolation as in the local paper. The high rows of \(z/\epsilon\) have \(H^{j_*}\) norm at most \(C^{j_*}2^{-N+j_*}\) by Hölder interpolation. On the low rows the inverse differs from the circle inverse by \(O(e)\) in the exponential matrix norm, so
\[
          \|w/\epsilon-W_N\|_{H^{j_*}}
             \le (C j_*)^{j_*}\big(e+2^{-N+j_*}\big).
\]
The coefficient estimate (6) of the local paper for degree two therefore permits replacement by \(W_N\) at an exponentially small cost. Indeed use its bilinear version and the same two-frequency summation, with fixed base norm \(H^8\) for low orders. The estimate also permits replacing the reference by the circle in the quadratic expression. For the finite input \(W_N\), each coefficient through \(j_*\) has the uniform bound \((C j_*)^{2j_*+C}\) even in a fixed complex neighborhood of \(e=0\). Use the analytic fixed-coordinate formulas in the coefficient proof, where the nonzero constant leading Hessian remains bounded away from zero. Cauchy in \(e\) gives the required \(O(e)\) factor at this cost. Finally by (10) there, the terms of degree at least three after division by \(\epsilon^2\) cost at most \(\epsilon(C j_*)^{2j_*+C}\). These bounds prove (6).

### Analytic control away from zero of the linear term

For every fixed \(0<R<\pi/2\), for large \(N\) the function
\[
                       L_N(u)=c\,DB(H)v/\epsilon^2
\]
is holomorphic for \(|u|\le R\) and satisfies
\[
                        \sup_{|u|\le R}|L_N(u)|\le N^{C_R}.    \tag{7}
\]
We detail why a polynomial bound suffices even though the comparison displacement was divided by \(\epsilon^2\).

For the outer action, remove the analytic factor \(2c g\) as in §6 of the local paper. For \(e\) small it is uniformly analytic on this disk and near zero it is \(u^2\) times a uniformly invertible germ. The normalized Fourier expression is a cosine series with coefficients bounded by \(C\epsilon^{-1}(C e^2)^m\) at indices \(2m\). This follows from the Fourier series of \(\operatorname{dn}\) and \(Q=O(e^2)\), using the logarithmic expansion for the complementary \(K\) at [DLMF §19.12](https://dlmf.nist.gov/19.12). The tail past \(m_0=\lceil C_3\log N\rceil\) is at most \(\exp(-N)\) on the disk for sufficiently large \(C_3\) by (9) of the local paper and \(e\le\exp(-N/C_0)\). On a smaller fixed disk the first \(m_0+1\) Taylor coefficients in \(u^2\) of the remaining polynomial in \(\cos(2u)\) have size at most \(C^{m_0+1}\). Indeed divide (6) by the known analytic factor using its order-two zero and use the uniform bound on the circle quadratic expression in a small disk depending only on \(n_1\). The discarded tail costs exponentially little here by Cauchy estimates. As a polynomial in \(\sin^2 u\) the retained sum has degree \(m_0\). The analytic inverse of \(\sin^2 u\) in \(u^2\) at zero gives coefficients bounded by \(C_4^{m_0+1}\) in that polynomial. This proves (7) on the whole disk.

For the inner action use (20) of the local paper, including division by \(\epsilon^2\). For small \(e\), its analytic variable \(\tau\) tends to \(\tan^2 u\) uniformly on \(|u|\le R\) and stays bounded. Indeed solve \(F(\phi,k)=2uK(k)/\pi,\ \sqrt\lambda=b\sin\phi,\ k^2=e^2/(1-\lambda)\) near \(\phi=u\). The derivative in \(\phi\) of the implicit equation at \(e=0\) is one throughout the disk. The analytic factor \(-2c\sqrt\lambda K(e)/K(k)\) is uniformly bounded there and near zero equals \(u^2\) times an invertible analytic germ. For the assertion about \(c\), the edge angles can be written using the midpoint parameter \(\varphi=\operatorname{am}(2K(k)x/\pi,k)\) and the analytic incidence formula \(\sin\delta=\sqrt\lambda/\ell(\varphi)\). On the compact step disk they continue for small \(e\) from the circle angles, with \(\delta=u\) at \(e=0\), since \(\cos u\ne0\). The shifted angle arguments range over a bounded imaginary strip. The weight \(W/u\) continues from \((\sin u)/(2u)\), uniformly nonzero, giving the asserted continuation of \(c\).

Now the terms of the normalized series (20) past \(m_0\) cost at most \(\exp(-N)\) on the disk by the explicit factor \(e^{2m}\) and \(\|f\|_2\le C\epsilon\), increasing \(C_3\) as needed. The first \(m_0+1\) coefficients in \(\tau\) are bounded by \(C^{m_0+1}\) by (6), division by the known factor and local analytic inversion. This gives (7) also in this case.

### Detecting a nonelliptic harmonic

The circle expressions in the two models are
\[
 \begin{split}
  \mathcal Q_0^{\rm in}(W_N)
      &=\sum_{n\ne0} |(W_N)_n|^2
                 \big(n\sin u\cot(nu)-\cos u\big)^2,\\
  \mathcal Q_0^{\rm out}(W_N)
      &=\sum_{n\ne0} |(W_N)_n|^2
          \big(n\tan u/\sin(nu)-\cos(nu)\sec^2u\big)^2 .
 \end{split}                                                     \tag{8}
\]
These follow by the circle Hessians in §1 and the inner hierarchy calculation. The only possible nonzero poles for \(|u|<\pi/2\) are at \(t=\pi p/n\). In either expression the principal parts are nonnegative multiples of \(1/(u-t)^2\), with no simple pole, by expanding the parentheses. They are strictly positive for each contributing nonzero mode.

If the limiting \(w_*\) has a nonzero harmonic of order \(n\ge3\), choose \(R\) strictly between \(t=\pi/n\) and \(\pi/2\), avoiding the finitely many poles for all \(|m|\le n_1\). Residues in (8) at order \(2j_*\) give the lower bound
\[
           c_5(2j_*+1)t^{-2j_*-2}-C_R R^{-2j_*}
\]
for the coefficient, since the contributing amplitude stays bounded below. The possible contributions at other enclosed poles have the same sign. But (6) and (7) bound that coefficient above by
\(2N^{C_R}R^{-2j_*}+O(\exp(-c_2 N))\).
This is impossible as \(j_*\sim\sqrt N\). Hence only harmonics of orders at most two remain.

## 4. The last harmonic

Return to the support angle. The mean variation vanishes by the linear perimeter equality, and our gauges remove order one and the sine of order two. At \(e=0\) the fixed reference coordinate is an angular translation. Thus the preceding conclusion gives
\[
                     v(\theta)=d\cos(2\theta)+o(\epsilon),
                             \qquad |d|\asymp\epsilon
\]
in each fixed smooth norm. Here \(d\) is the real cosine amplitude. The reference amplitude is \(e^2/4+O(e^4)\), so \(d\ge -e^2/4+O(e^4)\) by the orientation choice.

Use equality of \(c_*\), writing \(r_H=H+H''\) and \(V=v+v''\). We have
\[
  0=\tfrac13\langle r_H^{-2/3}V\rangle
           -\tfrac19\langle r_H^{-5/3}V^2\rangle+O(\epsilon^3).
\]
Since \(\langle V\rangle=0\) and
\(r_H^{-2/3}=1+e^2/6+(e^2/2)\cos(2\theta)+O(e^4)\), this gives
\[
              0=-e^2 d/4-d^2/2+o(\epsilon(e^2+\epsilon)).
\]
Dividing by \(d\) forces \(d=-e^2/2+o(e^2)\), contradicting the orientation. This finishes Case 2 and the theorem.
