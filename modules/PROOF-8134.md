# Detecting deformations of an ellipse from the formal outer-length action

This is a partial answer to [PC-8134](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8134). It uses the outer-length model alone. The comparison table can have arbitrary positive eccentricity. No actual values of Mather's function away from zero are prescribed. The argument proves second-order rigidity, and hence local recognition by finitely many coefficients in every finite-dimensional analytic family. It does not yet show that an arbitrary single smooth table with all the same coefficients must be an ellipse.

## 1. Statements

Use the support function \(h(\theta)\) of a smooth strictly convex table of positive curvature. Thus \(r=h+h''>0\) is its radius of curvature. Let \(B(h)\) denote the formal series at zero of the **positive** minimum circumscribed perimeter per step, as in [Baracco, Bernardi and Fierobe, §3](https://arxiv.org/pdf/2504.11915). We write the rotation number as \(u/\pi\), so that one step has angle \(2u\). Derivatives of \(B\) with respect to the shape are taken coefficientwise.

**Theorem 1.** Let
\[
 H(\theta)=\sqrt{a^2\cos^2\theta+b^2\sin^2\theta},\qquad a>b>0 .
\]
For any real smooth periodic functions \(v,p\), suppose
\[
 DB(H)v=0,\qquad D^2B(H)[v,v]+DB(H)p=0.                   \tag{1}
\]
Then \(v\) is a linear combination of \(\cos\theta,\sin\theta,H'(\theta)\). Conversely every such \(v\) satisfies (1) for some \(p\).

**Consequences.**

1. In every smooth one-parameter family through the ellipse with all formal coefficients fixed, all Taylor coefficients of the deformation vanish after translation and rotation. In particular any real-analytic deformation in the parameter is isometric.
2. Fix **any** finite-dimensional real-analytic family of smooth support functions through \(H\). Locally in its parameters there is a finite integer \(N\) such that equality with \(H\) of the outer-length coefficients up to order \(N\) forces congruence. The same assertion holds for arbitrary finite sets of smooth functions added to \(H\) with sufficiently small real coefficients. No angular analyticity is needed for these functions.

Real-analytic dependence here means analytic dependence in each finite \(C^m\) norm near the reference parameter. These assertions are proved in Section 7. For a disk the first and third terms already give global recognition by strict concavity, as in [Baracco, Bernardi and Fierobe, Theorem 6](https://arxiv.org/pdf/2504.11915).

The [previous B-level result](https://github.com/fykuang02/PC-8134/blob/v1/README.md) gives one-sided harmonic restrictions in either model near a circle. It gives rigidity with both models together there. The new point here is to recover the linear constraints from **all rational resonances** using only the second shape variation of the **formal** series of one model. The argument imposes no extra harmonic restriction on the unknown.

## 2. A stationary-action formula for the coefficients

Let \(\langle\cdot\rangle\) denote normalized integration over a period of length \(2\pi\). The generating function in normal angles of supporting lines is, up to a coboundary,
\[
 L_h(y,z)=(h(y)+h(z))\tan((z-y)/2),\qquad 0<z-y<\pi.
\]
Indeed the sum of the two tangent distances is this expression plus \(h'(z)-h'(y)\). This follows by projecting the intersection onto the two unit tangents and subtracting the tangential coordinates of the contact points. The extra derivatives telescope. Direct differentiation and integration by parts give
\[
 -L_{12}(y,z)=\frac{1}{2\cos^3((z-y)/2)}
     \int_y^z r(t)\cos(t-(y+z)/2)\,dt>0 .                  \tag{2}
\]
Subtracting \(\int_y^z h\) from \(L_h\) leaves a function with expansion \(r((y+z)/2)(z-y)^3/12+O((z-y)^5)\). The integral has constant mean \((2u)\langle h\rangle\) on pairs \((y(x),y(x+2u))\) for any increasing lift of a circle diffeomorphism of degree one.

We use a formal smooth lift \(y=y(x,u)\), even in \(u\), stationary for
\[
  \mathcal A_h(y,u)=\langle L_h(y(x),y(x+2u))\rangle .
                                                               \tag{3}
\]
Its leading coordinate \(y_0(x)\) is the inverse of
\[
 X_0(\theta)=\langle r^{1/3}\rangle^{-1}
                 \int_0^\theta r(t)^{1/3}\,dt .
\]
Indeed, put \(y=y_0(x+f(x,u))\) with \(f\) of zero mean. The action minus the perimeter term, divided by \((2u)^3\), is even in \(u\). Its leading term is
\[
      \frac{\langle r^{1/3}\rangle^3}{12}\langle(1+f')^3\rangle .
\]
The stationary equation on mean-zero functions at \(u=f=0\) has linearization a positive constant times \(-\partial_x^2\). It therefore determines the smooth mean-zero coefficients of \(f=O(u^2)\) successively. The unprojected equation follows because shifting \(x\) leaves (3) unchanged and the derivative of \(x+f\) has mean one. The full Euler equation is
\[
   L_1(y(x),y(x+2u))+L_2(y(x-2u),y(x))=0.                   \tag{4}
\]
All these identities hold as formal series. There is no convergence assumption on \(f\).

For clarity, (3) at this formal solution gives exactly \(B(h)\). Truncate to any desired order so that (4) has uniform error \(O(u^M)\), with \(M\) arbitrarily large. Use \(T(y(x))=y(x+2u)\) for the resulting real diffeomorphism for small positive \(u\). Choose a primitive \(P\) on the line of \(-L_1(t,Tt)\), with periodic derivative. By (4), \(P'(t)= L_2(T^{-1}t,t)+O(u^M)\). At fixed \(y\), the derivative in \(z\) of
\[
    L_h(y,z)-P(z)+P(y)
\]
is \(L_2(y,z)-L_2(T^{-1}z,z)+O(u^M)\). The difference is negative for \(z<Ty\) and positive for \(z>Ty\), by (2). Consequently this expression is minimized at \(z=Ty\) up to \(O(u^M)\), uniformly over admissible \(z\). Its value on \((y,Ty)\) is constant up to that error by the derivative along the graph. The sum of the primitive increments for a one-turn polygon is fixed. At \(u=\pi/q\) one orbit of \(T\) is an admissible competitor with \(q\) steps and one turn. The minimum mean action therefore agrees with (3) up to \(O(u^M)\). Since equality to every order on this sequence identifies the formal coefficients, the formula follows.

For each order all operations depend smoothly on \(h\) in a sufficiently high finite norm. Coefficients are real analytic in any family as specified in Section 1. To see this without assuming analytic dependence of the inverse coordinate in a function space, express every coefficient at \(x=X_0(\theta)\). Differentiation in \(x\) is multiplication by \(\langle r^{1/3}\rangle r^{-1/3}\) followed by differentiation in \(\theta\). Means use the weight \(X_0'\), and mean-zero primitives use this same weight followed by subtraction of a mean. Taylor substitution at each fixed order uses only finitely many derivatives, products, integrations and positive powers or inverse powers of positive functions. This also justifies coefficientwise variation in (3) and (4).

## 3. The ellipse and its first variation

Let \(e=\sqrt{1-b^2/a^2}\), use Jacobi functions of modulus \(e\), and write
\[
 K=K(e),\quad \kappa=2K/\pi,\quad
 \Theta(x)=\operatorname{am}(\kappa x,e),\quad
 d(x)=\operatorname{dn}(\kappa x,e),\quad
 g(u)=\frac{\operatorname{sn}(\kappa u,e)}{\operatorname{cn}(\kappa u,e)} .
\]
Thus \(H(\Theta(x))=a d(x)\), \(\Theta'=\kappa d\). The radius of the ellipse is \(a^2b^2/H^3\), so \(\Theta\) is the leading lift in Section 2. The [Jacobi addition formulas](https://dlmf.nist.gov/22.8) give
\[
 \tan\frac{\Theta(x+u)-\Theta(x-u)}2=g(u)d(x).              \tag{5}
\]
Indeed use the difference of the sines divided by the sum of the cosines. The removable zeros follow by continuity. For \(0<u<\pi/2\) the angles are ordered with increment smaller than \(\pi\).

In fact \(y=\Theta\) is stationary for every such \(u\). One direct verification uses (2). Writing \(\widetilde L(x,z)=L_H(\Theta(x),\Theta(z))\), the formula for \(L_{12}\) equals, equivalently,
\[
 -\widetilde L_{12}=\frac12\Theta'(x)\Theta'(z)\sec^2\delta
 \left[H'(\Theta(z))-H'(\Theta(x))
        +(H(\Theta(x))+H(\Theta(z)))\tan\delta\right],
\quad \delta=(\Theta(z)-\Theta(x))/2.
\]
Alternatively, one can verify stationarity directly from (5) as follows. Put \(X=\kappa x\), \(U=\kappa u\), \(s=\operatorname{sn}U\), \(c=\operatorname{cn}U\) and \(D=\operatorname{dn}U\). The addition formula for \(\operatorname{dn}\) gives
\[
  \widetilde L(x-u,x+u)
      = 2a\frac{sD}{c}
           \frac{\operatorname{dn}^2 X}{1-e^2s^2\operatorname{sn}^2 X}.
\]
Using \(\operatorname{dn}^2 X=1-e^2\operatorname{sn}^2X\) and the addition formula for the Jacobi zeta function \(Z\), this expression is a function of \(u\) alone plus \(a[Z(X+U)-Z(X-U)]\). In detail,
\[
 Z(X+U)-Z(X-U)=2Z(U)-
       \frac{2 e^2 s c D\operatorname{sn}^2 X}{1-e^2s^2\operatorname{sn}^2 X}.
\]
The formula for \(Z\) follows by differentiating its addition identity with \(Z'=\operatorname{dn}^2-E(e)/K(e)\), or directly by the Jacobi addition formulas and evaluation at \(X=0\). Hence \(\widetilde L\) is a function of \(z-x\) plus a coboundary. This proves (4), and
\[
 c_0(u)=-\widetilde L_{12}(x,x+2u)
\]
is independent of \(x\), positive for \(0<u<\pi/2\) and analytic with a simple zero at zero by (2).

Write \(w=v\circ\Theta\), and use Fourier coefficients \(f_k=\langle f e^{-ikx}\rangle\). For the variation \(v\), the midpoint form of the perturbation is
\[
 M(x,u)=g(u)d(x)[w(x-u)+w(x+u)] .
\]
Stationarity gives
\[
 DB(H)v=\langle M\rangle=2g(u)\sum_{j\in\mathbb Z}d_j w_{-j}\cos(ju).     \tag{6}
\]
The [Fourier series of dn](https://dlmf.nist.gov/22.11) has \(d_j=0\) at odd frequencies and
\[
 d_{2j}=\frac{\pi}{K}\frac{Q^{|j|}}{1+Q^{2|j|}},\qquad
 Q=\exp(-\pi K(\sqrt{1-e^2})/K)\in(0,1).
                                                               \tag{7}
\]
Thus (6) is real analytic on \((-\pi/2,\pi/2)\) even for smooth \(v\). If the first condition of (1) holds, analyticity of the cosine series on a strip yields
\[
               w_0=0,\qquad \Re w_{2j}=0 \quad (j\ne0).        \tag{8}
\]

## 4. The second variation and double poles

Use lifts of the form \(y(x)=\Theta(x+f(x))\) with \(\langle f\rangle=0\). At the ellipse \(f=0\) for every step. Section 3 shows that the Hessian in \(f\) is
\[
        c_0(u)\langle(\Delta f)^2\rangle,\qquad
        \Delta f(x)=f(x+2u)-f(x).
\]
The mixed variation is \(\langle Ff\rangle\), where
\[
 F(x)=\tfrac12[(\partial_x-\partial_u)M(x+u,u)
                     +(\partial_x+\partial_u)M(x-u,u)].
\]
Here the partial derivatives act on the arguments of \(M\) before evaluation. In particular \(F_0=0\) and
\[
 F_k=i(k\cos(ku) M_k-\sin(ku)M'_k).
\]
Define
\[
 D_k=g(u)\sum_l d_l w_{k-l}\cos(lu),\qquad
 E_k=g(u)\sum_l d_l w_{k-l}\sin(lu).
\]
Then \(M_k=2(\cos(ku)D_k+\sin(ku)E_k)\), so
\[
 F_k=2i[kD_k-\sin(ku)(\cos(ku)D'_k+\sin(ku)E'_k)] .
\]

Since the action is linear in the support function, differentiating stationarity once gives
\[
 \mathcal Q=-c_0D^2B(H)[v,v]
  =\sum_{k\ne0}\frac{|F_k|^2}{4\sin^2(ku)}
  =\sum_{k\ne0}
    \left|\frac{kD_k}{\sin(ku)}-\cos(ku)D'_k-\sin(ku)E'_k\right|^2 .
                                                               \tag{9}
\]
Indeed the variation of the stationary point is
\(-(c_0\Delta^*\Delta)^{-1}F\) on mean-zero functions. The inverse exists as a formal Laurent series since the leading operator is a positive multiple of \(-u^3\partial_x^2\). Equation (9) is initially coefficientwise. All coefficients converge absolutely by smoothness, since any fixed-order operation costs at most polynomial growth in the frequencies. In complex formulas the notation \(|A|^2\) means \(A(u)\overline{A(\bar u)}\), with real parts polarized in the same way.

There is an exact decomposition
\[
 \mathcal Q=-\partial_u\sum_{k\ne0} k\cot(ku)|D_k|^2+\sum_{k\ne0}R_k,
\qquad
 R_k=-2k\Re(\overline{D_k} E'_k)
             +|\cos(ku)D'_k+\sin(ku)E'_k|^2.                 \tag{10}
\]
The derivative accounts for the entire singular part. Each pole at a nonzero real \(t=\pi j/k\) has principal part \(|D_k(t)|^2/(u-t)^2\). In particular there is no simple pole and all leading coefficients have the same sign. By (1) and (6), the formal series (9) is the series of \(c_0 DB(H)p\), a real analytic function on \((-\pi/2,\pi/2)\).

## 5. Recovering the resonances from a formal series

The difficulty is that the poles in (10) accumulate at zero. We give the estimates in a form that also applies to the inner model.

**Lemma 2.** Let \(w=(w_k)_{k\in\mathbb Z}\) be rapidly decreasing. Suppose
\[
 S=-\partial_u\sum_{k\ne0} k\cot(ku)|D_k(u)|^2+\sum_{k\ne0}R_k(u)
                                                               \tag{11}
\]
is a formal series, with holomorphic factors satisfying for some \(r,\sigma,C>0\), on \(|u|\le 3r\),
\[
 |D_k(u)|\le C |u| e^{C|ku|} B_k,\quad
 |R_k(u)|\le C(1+|ku|) e^{C|ku|}B_k^2,\quad
 B_k=\sum_m e^{-\sigma|k-m|}|w_m| .
                                                               \tag{12}
\]
Use the usual complex modulus in estimates. For sufficiently large \(|k|\) put \(a_k=\pi/|k|\) and \(z_k=D_k(a_k)/a_k\). Suppose that the remaining finitely many \(z_k\) are defined by bounded linear functionals of \(w\) and that
\[
        B_k\le C\sum_m e^{-\delta|k-m|}|z_m|                 \tag{13}
\]
for some \(\delta>0\). If \(S\) is convergent at zero, then \(z\) has finite support, \(w\) decays exponentially, and \(D_k(t)=0\) at **all** resonances \(t=\pi j/k\) in some fixed punctured interval around zero. The series of functions (11) then represents its Taylor series in a neighborhood of zero.

*Proof.* In the following bounds constants independent of \(k,N\) may increase. For \(N\) sufficiently large put \(\rho=\min(r,N/|k|)\). One can choose \(r_{k,N}\in[\rho,2\rho]\) so that \(|\cot(ku)|\) is uniformly bounded on the circle \(|u|=r_{k,N}\). Indeed \(|k|\rho\ge\min(r,1)\). Choose \(|k|r_{k,N}\) at a fixed positive distance from \(\pi\mathbb Z\), possible in every such interval. When the imaginary part of \(ku\) is sufficiently small its real part is close to one of the two real intersections. Otherwise the hyperbolic sine bounds the denominator away from zero relative to the numerator.

Apply the residue theorem on this circle to the coefficient of degree \(2N+1\) of \(k\cot(ku)|D_k|^2\). The singularity at zero is removable. Multiply by \(-(2N+1)\), and use (12) for the boundary integral and the coefficients of \(R_k\). This gives
\[
 [u^{2N}]S=(2N+1)\sum_{k\ne0}
      \sum_{0<|t|<r_{k,N},\ t\in (\pi/k)\mathbb Z}
          \frac{|D_k(t)|^2}{t^{2N+2}} + \mathcal E_N,
\]
\[
 |\mathcal E_N|\le C^{2N}\|w\|_2^2
         +(C/N)^{2N}\sum_k |k|^{2N} B_k^2 .                   \tag{14}
\]
For the first boundary integral the bound before summing is
\(C(2N+1)|k|r_{k,N}e^{C|k|r_{k,N}}r_{k,N}^{-2N}B_k^2\).
Here \(|k|r_{k,N}\le 2N\). The other integral is bounded similarly. Each sum is absolutely convergent for fixed \(N\) by rapid decrease.

Young's convolution inequality applied to (13) yields
\[
 \sum_k |k|^{2N}B_k^2\le
 C^{2N}\sum_m |m|^{2N}|z_m|^2+(CN)^{2N}\|w\|_2^2 .
\]
Indeed \(|k|^N\le 2^N(|m|^N+|k-m|^N)\),
\(\sum_j|j|^N e^{-\delta|j|}\le (CN)^N\), and \(\|z\|_2\le C\|w\|_2\) by (12) and the finite low rows. All \(a_k\) for \(|k|\) above a fixed cutoff occur in the inner sum in (14), uniformly for large \(N\). Keeping only these terms, using convergence of \(S\), and allowing the finite low rows in the constant gives
\[
 (2N+1)\pi^{-2N}\sum_k |k|^{2N}|z_k|^2
     \le C_w^{2N}+(C/N)^{2N}\sum_k |k|^{2N}|z_k|^2 .
\]
Absorb the last term. Any fixed nonzero \(z_k\) would now imply a uniform upper bound on \(|k|\) by taking \(2N\)-th roots. This proves finite support. Equation (13) gives exponential decay of \(w\).

Consequently the error in (14) grows at most exponentially. Fix any \(k\) and any resonance \(0<|t|<r\). It occurs in (14) for every sufficiently large \(N\). Positivity implies \(D_k(t)=0\) when \(|t|\) is below a positive cutoff independent of \(k\). To see that (11) is now an actual holomorphic sum near zero, use a smaller fixed \(r\) with \(2r\) below this cutoff. The same circles with radii in \([r,2r]\) bound the pole-free primitives by the maximum principle. Choose \(r\) small enough that the exponential decay in \(B_k\) dominates (12). Normal convergence on a smaller disk and termwise differentiation prove the last assertion. \(\square\)

For the outer model (12) follows immediately from (7) and (10), using \(D_k,E_k=O(|u|B_k)\) and \(D'_k,E'_k=O(B_k)\) on a disk. To check (13) let \(T:w\mapsto z\) equal convolution by \(\kappa d\) in all low rows. In the high rows
\[
    T_{km}=\frac{g(a_k)}{a_k}d_{k-m}\cos((k-m)a_k).
\]
Thus \(|T_{km}-\kappa d_{k-m}|\le C|k|^{-2} e^{-\sigma'|k-m|}\) there, by (7). In the matrix norm given by the larger of the supremum row and column sums of \(|T_{km}|e^{\eta|k-m|}\) the perturbation is arbitrarily small for sufficiently high cutoff. This norm is submultiplicative. The convolution has a bounded inverse in the same norm for small \(\eta>0\), since \(1/d\) is analytic on a strip. The Neumann series gives an inverse with exponentially decreasing entries. Convolving with the weight in (12) gives (13), possibly with smaller exponent.

It remains to see resonances away from zero. Lemma 2 gives a strip of analyticity of \(w\). By (7) and (10) the functions on the right of (10) sum normally just above each compact real subinterval of \((0,\pi/2)\), on a sufficiently thin open upper strip. Indeed \(D_k,E_k\) and their derivatives decay exponentially there, the trigonometric factors cost at most \(e^{2|k\Im u|}\), and \(\cot(ku)\) and its derivative grow at most polynomially in \(|k|\) on compact subsets of that open strip. The identity theorem from the disk in Lemma 2 gives equality to \(c_0DB(H)p\) there. For \(0<t<\pi/2\), multiply (9) at \(u=t+iy\) by \(y^2\) and let \(y\downarrow0\). Since \(|\sin(ku)|\ge\sinh(|k|y)\), dominated convergence gives
\[
            0=-\sum_{k\ne0:\,kt\in\pi\mathbb Z}|D_k(t)|^2 .
\]
We have thus obtained
\[
        D_k(\pi p/k)=0,\qquad k\ge3,\quad 1\le p<k/2 .       \tag{15}
\]
No information on actual action values away from zero was used.

## 6. Inversion for the outer model

Divide (15) by \(g(\pi p/k)>0\). By (7) the even function on \(\mathbb Z/k\mathbb Z\)
\[
   A(p)=\sum_{j\in\mathbb Z} d_{2j}w_{k-2j}\cos(2\pi jp/k)
\]
is supported at zero for odd \(k\), and at zero and possibly \(k/2\) for even \(k\). The discrete Fourier transform gives
\[
 b_r=\sum_{j\equiv r\ (k)}d_{2j}w_{k-2j}
       +\sum_{j\equiv-r\ (k)}d_{2j}w_{k-2j}.
\]
This is constant in \(r\) for odd \(k\). It depends only on the parity of \(r\) for even \(k\).

Fix any integer \(m\) and take \(k\to\infty\) with its parity. Set \(r=(k-m)/2\). Then
\[
     Q^{-k/2} b_{(k-m)/2}\longrightarrow
        \frac{\pi}{K}\left(Q^{-m/2}w_m+Q^{m/2}w_{-m}\right).     \tag{16}
\]
Indeed the terms with \(j=r,k-r\) give the two displayed coefficients. Those with \(j=-r,r-k\) contain \(w_{2k-m},w_{2k+m}\) and tend to zero after scaling. All remaining terms are bounded by a geometric tail tending to zero by (7). When \(m=0\) the coincident terms are counted with multiplicity as required by the two sums.

For odd \(m\) the right side is independent of \(m\). One complex constant therefore determines all odd coefficients, since \(w_{-m}=\overline{w_m}\) and the two weights are unequal. For even \(m\) the right side is constant on each residue class modulo four. The class of zero vanishes by (8). The other class contributes at most one real parameter since (8) forces all those coefficients to be imaginary.

Hence the linear conditions (8) and (15) have real solution space of dimension at most three. Translations and rotations preserve every action. Their three derivatives \(\cos\theta,\sin\theta,H'\) satisfy (1) for suitable accelerations, hence satisfy (8) and (15). They are independent, since \(H'\) is nonzero and \(\pi\)-periodic. Every linear combination is realized by a path of isometries. This proves Theorem 1.

## 7. Consequences for actual tables

Translate the table to kill the first harmonic of \(h\), and rotate it to make the second Fourier coefficient real and positive. These operations are smooth near \(H\). Indeed \(\langle H\cos(2\theta)\rangle>0\) since \(H\) is a strictly increasing function of \(\cos(2\theta)\). The three gauge conditions exclude the entire space of infinitesimal isometries.

Suppose a smooth path of normalized tables through \(H\) has fixed formal coefficients to every order in its path parameter \(t\). If the first nonzero deformation is \(t^m v\), write \(p/2\) for its coefficient of degree \(2m\). Comparing orders \(m\) and \(2m\) gives (1). The intervening powers cannot contribute to the quadratic term at order \(2m\). Theorem 1 and normalization imply \(v=0\), a contradiction. This proves flatness.

For a finite-dimensional real-analytic family \(h_\tau\), let \(D(\tau)\) be the squared \(L^2\) distance from its normalized support function to \(H\). This scalar is analytic, even if the rotated support function need only be smooth in the parameter. Indeed the squared norm is unchanged by rotation. In the cross term rotate the analytic function \(H\) instead, through the analytic phase of the second harmonic. Translation merely removes the first harmonic.

The differences of all action coefficients are analytic germs at the reference parameter, by Section 2. By Noetherianity of the ring of convergent power series in finitely many variables, some finite subset generates their ideal. If noncongruent tables matching this subset accumulate at the reference parameter, apply [Ruiz, Curve Selection (7.2)](https://www.numdam.org/article/PSMIR_1986___4_29_0.pdf) to the common zero set of this subset with \(D>0\). This gives an analytic arc through the reference parameter in that set for positive arc parameter. Every action difference vanishes as a germ along this arc by ideal membership. No common domain for all the identities is needed. The preceding flatness argument makes \(D\) flat on the arc. Its analyticity makes it identically zero there near the endpoint, a contradiction. Taking the highest degree in the finite subset proves the second consequence and also excludes every nontrivial analytic deformation.

These conclusions concern a fixed arbitrary finite-dimensional family. The neighborhood and the number of coefficients are allowed to depend on the family. Neither a uniform bound on that number nor rigidity in a full smooth neighborhood follows from this argument.
