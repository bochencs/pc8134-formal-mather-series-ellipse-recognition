# The inner length model and the separatrix of the ellipse

This is the companion to [the outer model proof](PROOF-8134.md). The data here are the formal coefficients of the **negative maximal inscribed perimeter per step**, with no outer data. The conclusion is a partial answer to [PC-8134](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8134).

**Theorem 3.** Theorem 1 and both consequences in the outer proof hold for the inner model separately, for **every** nonround ellipse. Thus for smooth real \(v,p\) the conditions
\[
       DB(H)v=0,\qquad D^2B(H)[v,v]+DB(H)p=0                  \tag{17}
\]
force \(v\in\operatorname{span}\{\cos\theta,\sin\theta,H'\}\). Here \(B\) is the inner formal action. In every fixed finite-dimensional real-analytic family of smooth tables near an ellipse, agreement with that ellipse of a sufficiently long finite prefix forces congruence. The prefix and neighborhood can depend on the family.

We give a self-contained inversion of the linearized orbit conditions for all eccentricities. It uses resonances tending to the diameter as well as grazing resonances. In particular no basis theorem for the eccentricity-dependent Fourier system is assumed. Section 2 of the outer proof supplies the formal construction, its Lemma 2 handles positive double poles, and Section 7 gives the family conclusions.

[Huang, Theorem 1.4](https://arxiv.org/pdf/2610.24848) already classifies constant linear orbit sums at all rational rotations in any open interval, including all eccentricities. It can replace Sections 5–8 after (22), with (23) excluding changes of axes. We include a different proof using only sequences at the endpoints. The new inverse question addressed here is how to recover orbit constraints from the **formal action alone**. Huang starts with those linear constraints or assumes the actual persistence of rational caustics.

## 1. Dual generating function

Use the angles \(y,z\) of the right normals to consecutive oriented edges, in counterclockwise order. Write \(n(y)=(\cos y,\sin y)\), \(t(y)=n'(y)\), \(m=(y+z)/2\), \(\delta=(z-y)/2\). The action is
\[
       L_h(y,z)=-2h(m)\sin\delta,\qquad 0<z-y<2\pi .
\]
For one turn its minimum gives the negative maximal inscribed perimeter. Indeed a maximizing convex polygon has cyclic edge directions \(t(y_i)\). Its perimeter is the sum of the projections of its edges onto these directions. Grouping by vertices uses the vectors \(t(y)-t(z)=2\sin\delta\,n(m)\), so the maximum is bounded above by the maximum of \(-\sum L_h\). Conversely, take support points at the successive midpoints of the normal angles. They occur in cyclic order, and their polygonal perimeter dominates its projections onto the chosen directions. This proves the equality. One may work with suprema since strictly convex positive curvature excludes a repeated vertex at the one-turn maximum.

Here \(-L_{12}= (h+h'')(m)\sin\delta/2>0\). Adding \(\int_y^z h\) leaves the cubic term \((h+h'')(m)(z-y)^3/24\). Section 2 of the outer proof therefore applies with this cubic constant, with negative perimeter term, and with the larger admissible interval. We use \(s=2u\) for the step, and \(B\) for the corresponding formal stationary value. Only one-turn perimeters are needed to identify its coefficients.

## 2. Uniform coordinates on the confocal family

Keep \(a>b>0\), \(H\) and \(e=\sqrt{1-b^2/a^2}\) from the outer proof. Parametrize the impacts by
\[
  R(\varphi)=(a\sin\varphi,-b\cos\varphi),\quad
  \ell(\varphi)=\sqrt{a^2\cos^2\varphi+b^2\sin^2\varphi},
\quad n(m)=(b\sin\varphi,-a\cos\varphi)/\ell(\varphi).
\]
Then \(H(m)=ab/\ell\), \(dm/d\varphi=ab/\ell^2\). For \(0<\lambda<b^2\) set
\[
     \sin\delta=\sqrt\lambda H(m)/(ab),\quad 0<\delta<\pi/2,
  \qquad y=m-\delta,\quad z=m+\delta .
\]
Both angles increase with \(m\) because
\(\lambda(H^2+(H')^2)\le\lambda a^2<a^2b^2\).
At the ellipse
\[
 L_1=H(m)\cos\delta-H'(m)\sin\delta
       =\sqrt{H(y)^2-\lambda},\qquad
 -L_2=\sqrt{H(z)^2-\lambda}.
\]
Indeed the first two expressions for \(L_1\) are the projection of \(R\) on \(n(y)\) and the positive square root of its square. The difference between \(H(y)^2\) and that square is \((ab\sin\delta/H(m))^2\) by the two-dimensional determinant identity. The signs follow by continuity. This also verifies stationarity along these orbits.

The change of variables is explicit. Put
\[
  k=\frac{ae}{\sqrt{a^2-\lambda}},\quad
  F(\varphi,k)=\int_0^\varphi(1-k^2\sin^2 t)^{-1/2}\,dt,
  \qquad K=K(k)=F(\pi/2,k).
\]
Then
\[
 \frac{dy}{\sqrt{H(y)^2-\lambda}}
 =\frac{dz}{\sqrt{H(z)^2-\lambda}}
 =\frac{dm}{H(m)\cos\delta}
 =\frac{dF(\varphi,k)}{\sqrt{a^2-\lambda}} .
\]
Use the normalized integral of the leftmost density as coordinate \(x\) of period \(2\pi\), vanishing at \(y=-\pi/2\). Its inverse is denoted by \(y(x,s)\). In this coordinate each step is a translation by
\[
 s=\frac{\pi}{K}F(\arcsin(\sqrt\lambda/b),k),\qquad
 x+s/2=\frac{\pi}{2K}F(\varphi,k).                            \tag{18}
\]
To compute the step integrate at \(m=-\pi/2\), where \(\sin\delta=\sqrt\lambda/a\). On the upper half interval use
\(\tan t=\sqrt{(a^2-\lambda)/(b^2-\lambda)}\tan(y+\pi/2)\).
The integral becomes \(dF(t,k)/\sqrt{a^2-\lambda}\), with upper endpoint \(\arcsin(\sqrt\lambda/b)\). Symmetry at this impact gives the phase of the second formula.

The derivative of \(s\) in \(\lambda\) is strictly positive inside the interval. At fixed \(y\) the derivative of \(z\) is positive from the equation for \(L_1\) and \(L_{12}<0\). Differentiate the conjugacy \(X_\lambda(z)-X_\lambda(y)=s\) for the normalized coordinate \(X_\lambda\), then average in \(x=X_\lambda(y)\). The explicit parameter derivatives cancel by translation, leaving the positive mean of \(X'_\lambda(z)\partial_\lambda z\). The step is analytic in \(\sqrt\lambda\) at zero with positive derivative. It tends to \(\pi\) at \(b^2\) by (24) below. Thus \(y(x,s)\) depends real analytically on \(x,s\) for \(0\le s<\pi\), evenly in \(s\) near zero. The coordinate at zero is the one in the formal construction up to its additive origin.

## 3. A variable weight in the second variation

All quantities in this section refer to the ellipse. Use a subscript \(+\) for the shift \(x\mapsto x+s\), and \(-\) for its inverse. Define
\[
 \Delta f=f_+-f,\quad \Delta^* f=f_--f,\qquad
 b_0=\frac{y_s}{y_x},\quad W=-L_{12}(y,y_+)y_x y_{x,+}>0.
\]
The Hessian of the action in lifts \(y(x+f(x),s)\) is \(\langle W(\Delta f)^2\rangle\). Indeed its off-diagonal coefficients follow by differentiation, and the diagonal terms follow by differentiating stationarity in \(x\). Differentiating stationarity in \(s\), including the shifts, gives
\[
          W(1+\Delta b_0)=c(s),\qquad
          c(s)=\langle 1/W\rangle^{-1}.                        \tag{19}
\]
In detail, the derivative of the Euler equation multiplied by \(y_x\) is \(W_-(1+(\Delta b_0)_-)-W(1+\Delta b_0)\). Shift invariance forces constancy for irrational steps, and continuity extends it to all steps. Averaging after division by \(W\) gives the second formula. Here \(c\) has a simple zero at zero.

Write \(P=L_v\) and
\[
 V(x,s)=P(y,y_+),\quad J=P_2(y,y_+) y_{x,+},\quad
 U=V_x+\Delta^*J,\qquad V_s=b_0 V_x+(1+\Delta b_0)J .
\]
The mixed variation is \(\langle Uf\rangle\). Define the mean-zero formal solution of \(\Delta^*A=V_x\) by
\[
             A_n=-\tfrac n2(\cot(ns/2)+i)V_n,qquad n\ne0 .
\]
Here and below subscripts \(n\) are Fourier coefficients in \(x\). We use the same conjugate convention for complex variables as in the outer proof. Differentiating the stationary value and using linearity in \(h\) gives
\[
\begin{aligned}
  -cD^2B(H)[v,v]
  &=c\langle U(\Delta^*W\Delta)^{-1}U\rangle\\
  &=\langle(1+\Delta b_0)(A+J)^2\rangle-\langle V_s\rangle^2\\
  &=-\tfrac12\partial_s\sum_{n\ne0}n\cot(ns/2)|V_n|^2
    +c\left\langle\frac{P_1P_2}{L_{12}}\right\rangle
    -\langle V_s\rangle^2 .                                  \tag{20}
\end{aligned}
\]
For the second line solve \(W\Delta f=A+J-\alpha\) with the mean of \(\Delta f\) set to zero. Equation (19) gives \(\alpha=\langle(1+\Delta b_0)(A+J)\rangle=\langle V_s\rangle\). For the last line use
\[
  \langle\Delta b_0 A^2\rangle=\langle b_0(2A V_x+V_x^2)\rangle,
\quad
  \langle A^2+2A V_s\rangle
  =-\tfrac12\partial_s\sum_{n\ne0} n\cot(ns/2)|V_n|^2
       -\langle V_x V_s\rangle .
\]
The remaining local expression is
\((1+\Delta b_0)(J^2-V_x J)=c P_1P_2/L_{12}\).
All calculations hold coefficientwise. In particular (20) assumes no real inverse at rational steps.

## 4. Analyticity and all rational rotations

In the impact parameter write
\[
 f(\varphi)=v(m(\varphi))/\ell(\varphi),\qquad
 \xi_k(\varphi)=\frac{\pi}{2K} F(\varphi,k) .
\]
Then (18) gives
\[
 e^{-ins/2}V_n=-2\sqrt\lambda\,
       \frac1{2\pi}\int_0^{2\pi}
               f(\varphi)e^{-in\xi_k(\varphi)}\,d\xi_k(\varphi).     \tag{21}
\]
In particular \(DB(H)v=V_0\) extends analytically on \(0\le s<\pi\), even for smooth \(v\). The local terms in (20) are real analytic there too. Indeed \(P_1,P_2\) involve only \(v,v'\) at \(m\), independent of \(s\) when integrated in \(\varphi\), and \(c/L_{12}\) has a removable singularity at zero. The signed analytic root \(\sqrt\lambda\) is used near zero. By (17), the derivative sum in (20) has a convergent Taylor series with real analytic continuation throughout the same interval.

Apply Lemma 2 of the outer proof with \(s=2u\), \(D_n=e^{-inu}V_n/2\), \(R_n=0\). The phase cancels from the squared modulus. To check the estimates put \(t=\xi_e(\varphi)\), and use \(w(t)=f(\xi_e^{-1}(t))\). On a fixed narrow complex strip
\[
              \xi_{k(u)}(\varphi)=t+\eta(t,u),\qquad
              \eta=O(u^2),\quad \eta_t=O(u^2).
\]
Consequently \((1+\eta_t)e^{-in\eta}\) has Fourier coefficients bounded by \(C e^{C|n||u|^2}e^{-\sigma|j|}\) at frequency \(j\). This proves (12) by convolution. At \(u=\pi/|n|\), the corresponding multiplier differs from 1 by \(O(1/|n|)\) uniformly on the strip. Thus the high rows taking \(w\) to \(D_n(\pi/|n|)/(\pi/|n|)\) differ from a nonzero scalar multiple of the identity by entries bounded by \(C|n|^{-1}e^{-\sigma|n-j|}\). Complete the low rows with that scalar multiple of the identity. The same Neumann series as in the outer proof gives (13).

The lemma proves real analyticity of \(w\), hence of \(f\) and \(v\). It also gives the holomorphic identity near zero. On every compact step subinterval inside \((0,\pi)\), the coefficients \(V_n\) and their first step derivatives now decay exponentially on a narrow complex neighborhood by (18) and analyticity of \(f\). Continue (20) just above the real interval as in Section 5 of the outer proof. At any real \(u=t\) multiply its derivative sum by \((\Im u)^2\) and approach vertically. The differentiated cotangent terms give minus the sum of \(|D_n(t)|^2\) over all resonant indices. The other terms tend to zero. Dominated convergence follows from the exponential bounds and \(|\sin(nu)|\ge \sinh(|n\Im u|)\). Therefore
\[
 \int_0^{2\pi} f(\varphi)e^{-in\xi_k(\varphi)}\,d\xi_k(\varphi)=0
 \quad\text{if}\quad s=2\pi p/n,\quad 0<p<n/2.                \tag{22}
\]
Coprimality is unnecessary. Also
\[
           \int_0^{2\pi}f(\varphi)(1-k^2\sin^2\varphi)^{-1/2}
             \,d\varphi=0\qquad(e<k<1) ,                       \tag{23}
\]
by the first condition of (17) and analytic continuation of (21).

## 5. Resonances near half a turn give complex moment identities

Split \(f\) into the four parity components under the commuting reflections \(\varphi\mapsto-\varphi\) and \(\varphi\mapsto\pi-\varphi\) of the circle. Conditions (22) and (23) persist in each component, since \(\xi_k\) commutes with these reflections and the conjugate Fourier conditions also hold. Work in one component, with signs \(\sigma,\varepsilon\) respectively. Put \(\tau=\sigma\varepsilon\), so \(f(\varphi+\pi)=\tau f(\varphi)\). The component with both signs positive vanishes. Indeed expansion of (23) at \(k=0\) gives zero integral against every polynomial in \(\sin^2\varphi\), hence against every cosine of even frequency.

Set \(r=\operatorname{arctanh}e\), \(d=1-k^2\), and
\[
 r_d=K-F(\arcsin(\sqrt\lambda/b),k)
    =F(\arcsin(e/k),k)
    =\int_0^r(1-d\cosh^2 t)^{-1/2}\,dt .                      \tag{24}
\]
The middle equality follows from \(\operatorname{sn}(K-v)=\operatorname{cn}v/\operatorname{dn}v\), or by changing variables in the complementary integral. The last uses \(k\sin\varphi=\tanh t\). Thus \(r_0=r>0\), \(r_d\) is analytic near zero, and \(s=\pi(1-r_d/K)\to\pi\) as \(d\downarrow0\).

Let \(\Phi(x)\in(-\pi/2,\pi/2)\) have sine \(\tanh x\) and cosine \(\operatorname{sech}x\) for real \(x\). Write
\[
 G(z)=f(\Phi(z)),\quad
 X_d(z)=\int_0^z(1+d\sinh^2 t)^{-1/2}\,dt,\qquad
 T_d(z)=r X_d(z)/r_d .
\]
On the real axis \(X_d(z)=F(\Phi(z),k)\), with range \((-K,K)\) for real \(d>0\). On any fixed bounded rectangle including zero, \(X_d,T_d\) are holomorphic for sufficiently small complex \(d\), with branches chosen at zero. They approach the identity in the analytic norm on that rectangle, and are injective there by closeness of their derivatives to 1.

On a neighborhood of the real axis and in the two half planes \(|\Re z|>A_0\) for sufficiently large \(A_0\), the function \(G\) is holomorphic and bounded. For the latter assertion use the local inverse of cosine at \(\pm\pi/2\) and the uniform smallness of \(\operatorname{sech}z\) there. On the tails
\[
                 G(z+i\pi)=\varepsilon G(z),\qquad
                 G(-z)=\sigma G(z).
\]
Define the germ near \(\Im z=\pi\) by the first identity, using the known germ near the real axis. This agrees at both ends. No extension through the middle of this strip is assumed.

For any sufficiently large fixed \(A\) put \(R_A=[-A,A]+i[0,\pi]\). We claim that for all sufficiently small complex \(d\),
\[
 \oint_{\partial R_A}
       G(z)e^{-i\pi h T_d(z)/(2r)}T'_d(z)\,dz=0
       \quad(h\in\mathbb Z,\ (-1)^h=\tau).                  \tag{25}
\]
The prime denotes differentiation in \(z\).

First take a fixed positive such \(h\). For all large integers \(n\) of its parity take \(p=(n-h)/2\). At the corresponding parameter in (22),
\[
         r_d/K=h/n,\qquad
         \omega=\pi h/(2r_d)=\pi n/(2K).
\]
These \(d\) tend to zero. Write \(g_d(x)=f(\operatorname{am}(x,k))\) on the real line. Since \(g_d(x+2K)=\tau g_d(x)\), the product \(g_d(x)e^{-i\omega x}\) is \(2K\)-periodic. Equation (22) becomes its zero integral over \([-K,K]\).

Put \(A'=X_d(A)\), \(J_d=\int_0^\pi(1-d\sin^2 t)^{-1/2}\,dt\), so \(X_d(z+i\pi)=X_d(z)+iJ_d\) on the fixed rectangle wherever both sides are defined. On the two tail rectangles
\[
         [A',K]+i[0,J_d],\qquad [-K,-A']+i[0,J_d]
\]
the function \(g_d\) is holomorphic and satisfies
\(g_d(x+iJ_d)=\varepsilon g_d(x)\) on the two bottom edges. Here are details giving uniformity as \(K\) diverges. At every real point of the tails the Jacobi triple \((\operatorname{sn},\operatorname{cn},\operatorname{dn})\) is uniformly close to \((\pm1,0,0)\) by taking \(A\) large and \(d>0\) small. Indeed \(|\operatorname{cn}|\le\operatorname{sech} A\) and \(\operatorname{dn}^2=d+k^2\operatorname{cn}^2\). The triple obeys
\[
        (S,C,D)'=(CD,-SD,-k^2 SC).
\]
The two limiting triples are equilibria. Continuous dependence for this polynomial system along any vertical segment of bounded length keeps the solutions close to them, uniformly on segments of length at most \(4\) for sufficiently small \(d\), since \(J_d\to\pi\). This permits holomorphic composition with \(f\) in the same two angular neighborhoods as above. The stated imaginary shift identity holds near \(\pm A'\) by \(g_d(X_d(z))=G(z)\) and the two shift identities in \(z\), then along both tails by analytic continuation. For this step, the vertical images of \(z=\pm A+i t\) stay in the same holomorphic neighborhoods, by closeness of \(X_d\) to the identity on the fixed rectangle. One may enlarge the tails slightly at their inner ends for that purpose.

Integrate \(g_d(x)e^{-i\omega x}\) around both tail rectangles. The outer vertical edges cancel by real periodicity, continued along them. At the inner ends the vertical edges can be deformed to the images under \(X_d\) of the vertical sides of \(R_A\), with endpoints unchanged. Adding the central bottom and top integrals gives
\[
 \oint_{\partial R_A} G(z)e^{-i\omega X_d(z)}X'_d(z)\,dz
       =(1-\varepsilon e^{\omega J_d})
                     \int_{-K}^K g_d(x)e^{-i\omega x}\,dx=0 .
\]
Multiplying by \(r/r_d\) proves (25) on the sequence in question. Its left side is holomorphic in \(d\) at zero on a domain independent of \(h\), so (25) holds there. Negative \(h\) follow by using the conjugate real-frequency equations before continuation. For \(h=0\) when \(\tau=1\), use (23) in the same contour calculation.

## 6. From vanishing contour moments to analytic continuation

Write \(P_0=2r\), and choose \(L>A_0+4P_0+10\). Fix a large integer \(M\) with \(MP_0>2L+10\). All constructions use bounded rectangles, so we may first take \(A\) in (25) larger than \(L+(M+3)P_0+10\), and then make the allowed disk of \(d\) smaller. We show that
\[
 S_d(w)=\sum_{j=-M}^M\tau^j G(T_d^{-1}(w+jP_0))                \tag{26}
\]
initially defined near the real interval \((-L,L)\), has a jointly holomorphic extension in \(w,d\) throughout
\[
             |\Re w|<L,\qquad 0\le\Im w\le\pi
\]
and a small neighborhood of each interior horizontal segment. This assertion is about the sum. Its individual terms have not yet been continued.

Here is a contour proof. In the variable \(v=T_d(z)\) put \(g(v)=G(T_d^{-1}(v))\) on the transformed collar. For a short base rectangle with real interval \((a_0,a_0+P_0)\) meeting \((-L,L)\), integrate around the larger rectangle
\[
  D=[a_0-MP_0,a_0+(M+1)P_0]+i[-\epsilon,\pi+\epsilon]
\]
for sufficiently small \(\epsilon>0\). The bottom and top lie in the known horizontal collars and the sides in the known tails. By contour deformation (25) remains valid there for \(g(v)\,dv\) in place of \(G(z)T'_d(z)\,dz\) and phase variable \(v\). Let \(\alpha=0\) for \(\tau=1\) and \(\alpha=\pi/P_0\) otherwise. Use the kernel
\[
      K(v,w)=\frac{2\pi i}{P_0}
          \frac{e^{i\alpha(v-w)}}{e^{2\pi i(v-w)/P_0}-1}.
\]
Its poles in \(v\) are \(v=w+jP_0\) with residues \(\tau^j\). For \(\Im w<-\epsilon\), the integral
\((2\pi i)^{-1}\oint_{\partial D}g(v)K(v,w)\,dv\) vanishes by the geometric series and (25). For \(a_0<\Re w<a_0+P_0\) and \(-\epsilon<\Im w<\pi+\epsilon\) this integral is holomorphic. Just above the lower edge it equals (26) by the residue theorem, moving that edge up within the collar past all the poles at this height. It gives the desired extension. On overlapping base rectangles these extensions agree by the identity theorem. All collars may be taken uniform over the bounded range of base intervals, and dependence on \(d\) is holomorphic throughout.

For \(d=0\), use the infinitesimal change of variables
\[
 A_1(w)=-\left.\partial_d T_d(w)\right|_{d=0}
       =\frac18\left(\sinh 2w+\frac{\sinh 2r}{r}w\right).
\]
Differentiating an individual term \(G(T_d^{-1}(w))\) exactly \(j\) times in \(d\) at zero gives \(A_1(w)^j G^{(j)}(w)\) plus a linear combination of lower derivatives with holomorphic coefficients. Put \(m=2M\). For \(0\le j\le m\) differentiate (26) \(j\) times in \(d\) at zero and \(m-j\) times in \(w\). The top derivatives of the \(m+1\) functions \(G(w+lP_0)\), \(-M\le l\le M\), have coefficient matrix
\[
                    (\tau^l A_1(w+lP_0)^j)_{j,l}.
\]
Its determinant is a Vandermonde determinant times a nonzero sign. It vanishes only at a finite set in the closed bounded working rectangle. Indeed each difference between two distinct translates is a nonconstant entire function. Away from those points the equations are a linear system of ordinary differential equations of order \(m\) with holomorphic coefficients and holomorphic forcing. Starting at the real axis the functions, in particular the central \(G(w)\), can therefore be analytically continued along every path in this rectangle avoiding the finite set. Possible branches have not been excluded. For points outside the working rectangle with \(|\Re w|\ge L\), we already have the tail formula.

## 7. Eliminating all collisions except a pair

It is useful to distinguish a permanent coincidence from an equality of the first derivatives of two coordinates. If for two points \(z_1,z_2\) in the strip with \(z_2=z_1+2jr\), \(j\) a positive integer, we have
\[
        T_d(z_2)-T_d(z_1)=2jr\quad\text{for all small }d,      \tag{27}
\]
then \(j=1\) and
\[
                z_1=-r+i\pi/2,qquad z_2=r+i\pi/2.
\]
Indeed (27) means \(\int_{z_1}^{z_2}(1+d\sinh^2 t)^{-1/2}\,dt=2j r_d\). By (24), the right side is \(j\) times the same integral from \(-r+i\pi/2\) to \(r+i\pi/2\). Comparing coefficients gives equality of the integrals with every polynomial in \(\sinh^2 t\) in place of the integrand. In particular take \(\cosh(2nt)\) for \(n=1,2,\ldots\). Writing \(z_c=(z_1+z_2)/2\) yields
\[
        \cosh(2nz_c)\sinh(2njr)=j(-1)^n\sinh(2nr).
\]
If \(j>1\) this forces \(\cosh(2nz_c)\to0\), impossible by the double-angle identity. For \(j=1\) the first equation gives the stated pair in this strip. Conversely the pair satisfies (27) by (24).

We now extend the single-valued lower germ of \(G\) upwards as far as \(\Im z=\pi/2\), and through that line except at the pair. Here are the continuation details. Suppose a first obstruction occurs at a height \(0<y_0\le\pi/2\). There are only finitely many possible points at this height by Section 6. Indeed until such a height the ordinary differential equations give local continuation at every nonsingular point by a short segment from below. The two known tails complete the horizontal strip. At a point \(z_0\) in the exceptional set other than the pair, choose sufficiently small complex \(d\) so that the shifted points
\[
     Z_j(z_0,d)=T_d^{-1}(T_d(z_0)+jP_0),\qquad 0<|j|\le M
\]
avoid the entire finite exceptional set. This is possible because equality to any fixed exceptional point identically in \(d\) would imply (27), interchanging the two points if necessary. Points far on the tails already admit continuation there.

Near the real axis equation (26) reads
\[
    G(z)=S_d(T_d(z))-\sum_{0<|j|\le M}\tau^j G(Z_j(z,d)).      \tag{28}
\]
Continue it along a path from just above the real axis to \(z_0\), lying below height \(y_0\) except at the endpoint. One may keep the real part arbitrarily close to \(\Re z_0\) and avoid all finitely many preimages of the exceptional set under the shifts. For clarity, \(|\Re z_0|\le A_0\), so this narrow path is well inside the working rectangle. At \(d=0\) each shifted path stays in a narrow vertical band. For \(d\) sufficiently small every such band lies either in the working rectangle or entirely in a known tail, by the overlap of width \(L-A_0\). Extend the ordinary differential equations a little below the real axis using the collar if needed. Each shifted germ in (28) then admits continuation along its path and is holomorphic at the endpoint. The term \(S_d(T_d(z))\) is holomorphic there by Section 6. The right side thus extends the original lower germ through \(z_0\). No prior assertion of trivial monodromy for a shifted term is required.

This argument removes every possible obstruction below the middle line. More explicitly the finitely many candidate heights can be taken in increasing order. At each one the extensions agree on overlapping disks by agreement just below it. Between these heights continuation of the central germ is single-valued by continuation from below in the strip without exceptional points, with the tail values fixed by agreement. At the middle line it gives the same conclusion except at
\[
                 z_+=r+i\pi/2,\qquad z_-=-r+i\pi/2 .
\]

## 8. Local pole orders and dimension

Use (26) differentiated once in \(w\), and once instead in \(d\) at zero. These identities initially hold near the real axis and hence throughout the open lower half of the strip. Near \(z_+\) all terms except indices \(0,-1\) are now holomorphic across the middle line. It follows that
\[
  G'(w)+\tau G'(w-2r),\qquad
  A_1(w)G'(w)+\tau A_1(w-2r)G'(w-2r)
\]
extend holomorphically across \(z_+\). But
\[
          A_1(w)-A_1(w-2r)
                 =\tfrac12\sinh(2r)\cosh^2(w-r)
\]
has exactly a double zero there. Thus \(G'\) extends meromorphically across the middle line with at most second-order poles at the pair. On a band around this line the identity
\[
                    G'(i\pi-w)=-\tau G'(w)
\]
holds by meromorphic continuation from the tails. Such a band exists by compactness of the middle segment and the known tails. The residues \(R_\pm\) of \(G'\) satisfy \(R_-=\tau R_+\) by reflection and \(R_++\tau R_-=0\) by the first holomorphic combination above. Both vanish.

Consequently \(G\) itself extends meromorphically with at most simple poles at \(z_\pm\). The analogous reflection identity for \(G\) continues it through the upper half of the strip, agreeing with the prescribed top germ by agreement on the tails. Translation by \(i\pi\) with multiplier \(\varepsilon\) gives a meromorphic function on the plane. There is at most one complex dimension of possibilities in this parity component. Indeed the residue at one point determines the other by reflection. Zero residues would leave an entire function bounded on the tails and bounded on the remaining compact part of a period strip. Liouville's theorem makes it constant, which is excluded in each remaining parity component. The real solution space in a component has dimension at most one, since real-valued functions on the real axis that are real-linearly independent are also complex-linearly independent.

Together the three remaining parity components therefore give at most three real dimensions. As in the outer proof the infinitesimal translations and rotation give three independent examples satisfying (17), and thus all the linear conditions used here. This proves Theorem 3. The same normalization and analytic curve selection in Section 7 of the outer proof give the claimed finite-prefix and path consequences.

## Scope

The inner proof used only the single formal series in (17). Neither a foliation of the comparison table nor equality of actions on a positive interval is assumed. The exact confocal dynamics belong solely to the reference ellipse. The conclusion imposes no symmetry on the comparison family. Like the outer theorem, it does not establish global recognition of an isolated smooth table from its formal coefficients.
