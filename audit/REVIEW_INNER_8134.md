# PC-8134 independent review of the inner problem

I checked INNER-8134.md 1e4b44a5 against the saved card and prior review for the problem. I also checked the formal construction, Lemma 2 and the family argument in PROOF-8134.md, which the inner manuscript uses. I did not review all independent outer-model calculations.

**Result.** I found no blocking gap in Theorem 3. This is a second-order infinitesimal theorem at each nonround ellipse, with flatness along smooth parameter paths and local finite-prefix recognition in a prescribed finite-dimensional analytic family.
No conclusion for an arbitrary isolated unknown smooth table follows. The argument uses the negative inscribed action alone. Huang's Theorem 1.4 already addresses the inverse classification from actual linear orbit constraints on an open interval. The formal-to-resonant step here and the endpoint-only inversion needed in PC-10300 have different data.

## Stationary action

The normal projection identity and the converse construction with consecutive midpoint supports give the exact one-turn action. The mixed derivative is $-r(m)\sin\delta/2$, and the integral coboundary leaves the cubic coefficient $r/24$. The primitive argument of the companion §2 applies across the whole open step interval since the mixed derivative retains its sign. Successive Taylor coefficients in the normalized phase use only finitely many products, integrations, positive roots and derivatives when expressed at the base inverse coordinate. Thus each shape derivative is legitimate in some finite smooth norm, without assuming joint analyticity of a translated smooth function.

In the confocal formula, at fixed $y$ differentiation of $L_1=\sqrt{H(y)^2-\lambda}$ gives $z_\lambda>0$. Averaging the differentiated conjugacy cancels the two explicit coordinate variations. This proves the monotonicity needed for a step parameter. The half-step offset in (18) follows by reflection symmetry at the lower axial impact.

Differentiating the lift equation in phase gives the weighted Laplacian. Differentiating in the actual step adds the two explicit neighbors with opposite signs. Thus $W(1+\Delta b_0)$ is constant by irrational density and (19) follows by averaging its quotient by $W$. For the variation of the action, the constrained inverse only needs the formal mean-zero solution. Directly $A_n=inV_n/(e^{-ins}-1)$ and $A_-=A+V_x$. Hence
$$
\langle\Delta b_0 A^2\rangle=\langle b_0(2AV_x+V_x^2)\rangle,\qquad
\langle(1+\Delta b_0)(A+J)\rangle=\langle V_s\rangle .
$$

The real part of the cotangent pairing supplies the derivative term in (20) and the imaginary Fourier factor gives $-\langle V_xV_s\rangle$. The remaining expression is $(1+\Delta b_0)J(J-V_x)=cP_1P_2/L_{12}$. The step change $s=2u$ and $D_n=e^{-inu}V_n/2$ reproduce exactly the coefficient of the derivative in Lemma 2. The mean and local terms are analytic by changing to impact angle, with the common simple zeros in $c/L_{12}$ cancelling at zero.

## Resonance extraction

For a fixed coefficient order the rapid decrease and exponential convolution majorant suffice for absolute convergence after the adaptive radius choice. The contour residues of $k\cot(ku)$ are one at all nonzero resonances. At degree $2N+1$, differentiation and the residue subtraction give the positive $(2N+1)|D_k(t)|^2/t^{2N+2}$ term. The boundary estimate uses $|k|r_{k,N}\le2N$. In the high-frequency part this gives $(C/N)^{2N}|k|^{2N}B_k^2$. The low part is at most exponential in $N$.

The analytic coordinate variation at the first resonant point is $O(k^{-2})$ on a fixed strip. Its Fourier matrix after multiplying the phase is therefore within $O(|k|^{-1}e^{-\sigma|k-j|})$ of the limiting scalar diagonal. A high cutoff gives small exponentially weighted row and column sums. Adding the limiting low rows suffices for the convolution bound (13). The error term in the weighted moment estimate is absorbable against the positive first resonances since its ratio to $\pi^{-2N}$ tends to zero. Taking roots for each fixed $k$ gives finite support of $z$ and exponential decay of $w$. Applying the bound again uniformly excludes every pole sufficiently near zero. The maximum principle for each pole-free primitive gives normal convergence in a smaller disk. Above the positive real interval the analytic continuation and vertical limits are justified by exponential decay and the hyperbolic sine bound. No real inverse at rational shifts is required.

## Endpoint inversion

Equation (23) kills the even-even component by polynomial density in $\sin^2\varphi$. In each other component the strip-tail branches defined by cosine near the endpoints give the specified imaginary-period multiplier. In (24) the substitution $k\sin\varphi=\tanh t$ gives exactly the displayed complementary integral. For a fixed positive $h$ of the right parity, $r_d/K=h/n$ gives phase $\omega=\pi n/(2K)$. The real-period factor of the Jacobi composition cancels that of the exponential. A fixed large $A$ puts the real ends in small neighborhoods of the stationary Jacobi triples. On bounded vertical segments the polynomial ODE keeps them there uniformly as $K$ diverges. This justifies the imaginary shift by $iJ_d$ on both tails. The two outer vertical segments cancel, and the two horizontal factors differ by $\varepsilon e^{\omega J_d}$. No evaluation of $G$ inside the central rectangle is needed. For PC-10300 one infinite subsequence per fixed $h$ suffices by analytic continuation at $d=0$.

The Cauchy kernel in §6 has residue $\tau^j$ at $w+jP_0$. Below the lower edge its geometric expansion uses just the known parity moments. Raising that edge within the lower collar preserves these moments and produces precisely the finite translated sum by residues. Equality near the real interval patches the overlapping choices of base rectangle. The inverse-coordinate first variation is
$$
-\partial_d T_d(w)|_0=(\sinh(2w)+w\sinh(2r)/r)/8.
$$
The translated differences are nonconstant entire functions with no real roots by strict monotonicity, and any bounded closed rectangle has finitely many collisions. The differentiated sum therefore supplies a full linear system with invertible leading matrix off the finite set.

A persistent collision would give all the $\cosh(2nt)$ moments in §7. The double-angle recursion excludes a gap of more than one period and the first moment fixes the pair for a single period. At each earlier obstruction level a small generic $d$ moves every other shifted argument away from the finite exceptional set. A path can avoid all their preimages simultaneously. Continuation on each shifted path is sufficient, since (28) then extends the single-valued central germ from below on a disk. Overlaps agree below the level and hence on the disk intersections. This avoids assuming that the separately continued shifted germs already have trivial monodromy.

At the permanent pair the difference of the two derivative coefficients is $\sinh(2r)\cosh^2(w-r)/2$. Its double zero bounds poles of $G'$ by order two. Reflection gives $R_-=\tau R_+$ and the translated sum gives $R_++\tau R_-=0$. The residues thus vanish, excluding logarithms for $G$. The reflected periodic meromorphic extension has at most one free residue in each nontrivial parity. If it vanishes, Liouville and the parity force zero. This proves the three-dimensional upper bound, attained by the two translations and the rotation.

## Family consequences

The first nonzero normalized deformation at order $m$ contributes its square at order $2m$ with no mixed term from the intervening powers. This proves all-order flatness. In a fixed finite-dimensional analytic family the squared distance is analytic because rotation can be transferred to the analytic reference in the cross term. Finite generation of the ideal of analytic coefficient germs and curve selection apply to the finite common zero set with positive squared distance. Germwise vanishing along that arc suffices for flatness. No uniform finite prefix across families is asserted.

This review used local material and mathematical recalculation. It does not certify novelty or constitute a formal verification.
