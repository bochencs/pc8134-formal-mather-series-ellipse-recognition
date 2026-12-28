# PC-8134. Independent review of convergence and rigidity

I read the refreshed official card, prior note, ANALYTICITY e27378ee, CONVERGENCE c2950b17, the density argument in HIERARCHY-10300, §1 of ROUND and §§2–3 of PROOF-8134. See also REVIEW-INNER-8134 for the inner formal action. I checked the hypotheses of Theorem 1.1 in the archived Continuous Phase Foliations article. Its proof and the proof of its physical-collar input are external to this review.

**Finding.** I find no blocking gap in the two new notes. Given the cited phase-foliation theorem, the inner model gives global recognition and congruence for every fixed ellipse from the formal expansion alone. Both models give analyticity and a full invariant collar from convergence. The external classification concerns ordinary inner billiards, so global recognition of arbitrary nonround outer-length ellipses needs another argument. I did not review the separate local and near-circle conclusions here.

## Analyticity from the action

The speed in the normalized angle is \(c^3 e^{-2p}\), and the angle between two tangents is \(d e^{p(x)}I_{tu}\). Thus the normalized cubic inner increment really is \((P-Q)/v\) with a removable quotient. For the outer increment, expressing the tangent construction in normal angles gives \((h(\alpha)+h(\beta))\tan((\beta-\alpha)/2)\) after telescoping the support derivatives. Subtracting the corresponding arc primitive and integrating twice by parts gives (3) of ROUND and the second formula for \(\mathcal H\). Each has constant cubic coefficient. Antisymmetry forces the quartic coefficient to vanish because the cubic one is constant. Hence the linear derivative in the profile annihilates the affine-in-time term. A lone p mode at a vertex consequently gains two powers of \(|n|/L\). The joint analyticity is in the two listed arguments. No analytic regularity of the smooth input has been assumed.

The density \(1+h\) yields \(s=d+dH\) exactly. Lagrange inversion gives (6), including the power \(s^l\) and the order \(l-1\). A derivative on a radius \(1/L\) circle costs \((l-1)!L^{l-1}\), canceled up to constants exponential in l by \(s^{l+2}/(l!s^3)\). This preserves each shape vanishing order. For the Hessian, the lift variation \(-\partial^{-1}h\) converts the second variation of the base cubic into \(6A\operatorname{sinc}^2(ns/2)\). The projected Euler expansion now has no linear or constant term with zero shape inputs, after extracting this Hessian. Every remaining vertex of that kind has degree at least three, apart from the possible degree-two root.

A root carrying just the two opposite density modes has precisely half the Hessian multiplier. The two inverses there cancel down to one. The remaining edge frequencies are signed subsums. If a cut has absolute sum above \(L/2\), its positive side meets every other such positive side since the positive mass is L. The same holds for negative sides. Compatibility of cuts on a tree then forces nesting, so all large edges lie on a path. Different empty vertices on the path use disjoint off-path branches containing input vertices. Thus at most \(V-1\) large edges remain. In the Cauchy integral, \(j\) such inverse factors contribute at most \(C^j k^{2j-1}\) for \(j\ge1\). Integrating over angle is important here. A supremum bound alone would lose one power of k. The radius contributes exactly \((2\pi)^{-2k}L^{2k}\) up to an absolute factor. The analytic expansion at a fixed order is a finite sum of input degrees with absolutely convergent frequency sums, so no uniform complex continuation of the full input series is needed.

For the quadratic term without b, the coefficient of two modes depends only on \(ns\). Independently varying circle support by \(v=\cos(n\theta)\) gives \(\dot p=(n^2-1)v/3\) and \(\dot c=0\). The leading \(n^{2k+4}\) can come only from the two p inputs. Terms with b lose at least two derivative powers. At \(u=s/2\) the lift Hessians in the support actions are
\[
 2\sin u\sin^2(nu),\qquad 4\sec^2u\tan u\sin^2(nu).
\]
The mixed coefficients, after removing \(2i v_n\), are respectively
\[
 \cos u\sin(nu)-n\sin u\cos(nu),\qquad
 n\tan u-\sin(nu)\cos(nu)\sec^2u .
\]
The negative squared mixed term divided by the Hessian gives both leading constants in §4. Their nearest double poles at \(\pm\pi\) have the same sign. This gives the required \(k(2\pi)^{-2k}\) lower bound in absolute value.

In the factorial induction the derivative of \(b=e^{2p}\) at order j contains \(2p^{(j)}b\) plus products involving two positive orders below j. Putting the smaller order in supremum norm adds one derivative and costs at most \(R^{j-J-1}\) across those products. Their binomial factors cancel the relevant factorial ratios with a summable smaller-order weight. For general terms, split the remaining power of L between the two sign groups. The two largest derivative slots use the zero-sum constraint and Cauchy–Schwarz. Others use one extra derivative. If \(D_*=3\), every p has weight one. Otherwise \(D_*\ge4\) in the remainder and each sign group receives at most \(k-2\) extra powers. No b requires its kth derivative.

For the R budget, each active slot spends at least \(J-1\) and each inactive slot spends at least one, counting the two step powers for b. Three active slots already give the desired loss. Two in one group cost at most \(k+6-2J\) in exponent. An active unselected slot with inactive selected slot in its group must have derivative exactly J before the extra derivative. Its contribution is one. With two selected active slots the unused \(m-2\) slots yield the loss, or an explicit b gives the two powers if \(m=2\). These cases prove (13).

In a sign group the largest \(l_i\) is at least \(s_\pm/m\). Thus the selected \(t_i+1\) is at least \((s_\pm+1)/(3m)\). Its weighted factorial ratio is bounded by \(C^m(s_\pm+1)^{-6}\), and every other adjusted exponent is at most \(-5\). After the group sums, comparison with \((k!)^2/(k+1)^{16}\) costs \(C^m k^{4-D_*}\). The angular power and the division by the leading coefficient leave exponent \(2V-D_*\le0\) for \(V\ge2\), or \(3-D_*\le0\) for \(V=1\). Hence no order-dependent exponential loss multiplies the near-leading terms. The choice of H first, R second closes the derivative induction.

## From formal convergence to an exact complex action

For the canonical flow the pullback derivative of \(t\,dx\) is \(d(t\chi_t-\chi)\). I recover (6) with the indicated endpoint order. At stage a, \(v/w\) from \(g'(v)=w^2u\) is analytic near \(u=3A\) on the scaled branch. This permits continuation in w across zero even though the original positive-momentum chart uses a square root.
The initial displacement \(O(w^{a-3})\) changes the momenta by \(O(w^{a-2})\). Thus the two scaled endpoints have \(u-U=O(w^{a-4})\). The *difference* of their angular changes improves to \(O(w^{a-2})\), giving \(t,T=g'(w)+O(w^{a-1})\). The correction in (6) from using the base momenta is now \(O(w^{2a-4})\), which is beyond the order canceled for every \(a\ge5\). Normalization by input translation preserves the mean.

In the upper complex domain the triple of translates is important. Formula (9) controls all three with bound \(C|w|^{-5}\). Each component is solved directly in one fixed strip. Fourier identities impose the translation relation at the fixed point. The zero Euler mode vanishes by pairing with \(1+y'\) after translating the integral. The strip width dominates the imaginary step, so no shift of uncontrolled analytic data occurs.

With the K-mode projection and \(|w|\le r/K\) the bound improves to \(C|w|^{-3}\), and the projected solutions extend analytically to zero. The fixed-order Taylor recursion converges in every smooth norm because it uses only finitely many derivatives and the diagonal inverse on nonconstant modes. In a narrower Wiener norm omission of the larger solution's tail costs \(Ce^{-cK}\), and the common contraction absorbs the low-mode difference.

For \(K=\lfloor r/(4|w|)\rfloor\) all Taylor tails beyond \(J=\lfloor c_1 K\rfloor\) contribute \(O(2^{-J})\) for \(g,B_K\). For the first J orders one can telescope each Taylor coefficient using the disks \(r/(l+1)\). The extra factor is at most \(\exp(c_1(l+1))\) per term. Choosing \(c_1<c/4\) retains exponential accuracy uniformly up to both sides of the cusp.
Under \(z=-1/w\) the domain contains a full upper half-plane of sufficiently large height. The horizontal Fourier transform of the exponentially decreasing difference is analytic in a strip. Its negative-frequency values vanish by upward contour motion. Analyticity and inversion therefore force exact equality. Decay only along the positive real-step side would have been insufficient.

## All resonances and the real band

The first iterate has size \(O_*(\epsilon v^{-2})\), and its correction \(O_*(\epsilon^2 v^{-6})\). The Taylor action through quadratic order has stationary correction
\[
 -\frac1{2g''}\sum_{k\ne0}
     \frac{F_k F_{-k}}{(e^{ikw}-1)(e^{-ikw}-1)} .
\]
The product is bilinear at complex w. Replacing the triple by the first iterate costs at most \(O_*(\epsilon^3 v^{-8})\), also covering the cubic terms. Exactness gives (15).

Subharmonic averaging on a circle of radius \(2d\) covers the thin gap over the real interval. For centers at heights at most \(d/2\) the normalized imaginary coordinate has two simple zeros with derivatives uniformly separated from zero. The uncovered logarithmic loss is \(O((h/d)\log(1/\epsilon))\), bounded. Thus the mean estimate (16) is uniform through the real axis.

At a resonance \(w_0\) the displaced denominator is \(-4\sinh^2(kh)\), and multiplying by \((2ih)^2\) cancels its sign. The forcing at the center is \(ikf_k\), with the negative index its conjugate. All resonant leading terms are nonnegative. For the other modes up to H the denominator modulus at the displaced point is
\[
 4\left(\sin^2(kw_0/2)+\sinh^2(kh)\right)\gtrsim H^{-2}
\]
because the center has reduced denominator at most H.
After multiplication, the main losses relative to \(\epsilon^2\) are \(h^2H^2,\epsilon h^{-6},h\), all \(O(h)\). Above H the Fourier tail is negligible with fixed polynomial costs in strip widths. This gives (17) also when several modes resonate together.

For (18), near one zero of the divisor remove its own principal part and use Cauchy on the numerator. The other zeros have spacing \(2\pi/|k|\). The number of subtractions and the separation costs are polynomial in \(|k|,1/d\). Roots outside the trimmed set have a spare real margin. Thus the stated exponential Fourier width survives. The residual divided differences cost at most \(e^{|k||\Im w|}\) by integration along a segment. Interpolating the real residue estimate and the direct angular Fourier bound gives (19).

Positivity of \(\Re g''\) on the rectangle gives both injectivity and a margin of order \(\delta d\) in t. The flow and inverse solve the implicit endpoint problem in the stated small ball. At the next overlap \(10d_{n+1}<v<20d_{n+1}\) one has \(v>d_n/2\). Old angles and momenta differ from the base by \(O_*(\epsilon_n)\), so the inverse flow and the complex input translation fit within the retained domains. They yield the next stationary branch by uniqueness. The exact action transfers first on this overlap, then on the connected upper rectangle. Only a fixed number of polynomial losses in widths occurs within any single induction step. The decay of \(\epsilon_n\) absorbs these losses because \(1+n\le C(1+a/8)^n\) and M is chosen before \(\delta\).

The coordinate compositions converge with first derivatives on the nested real bands. Area preservation and the scaled near-identity estimate give an embedding. On overlapping bands, two disjoint ordered graphs at an irrational step would have lifts with a uniform positive difference by twist. In the angle coordinate of the lower graph, the upper advances by strictly more than w uniformly, contradicting equality of translation numbers. Intersection forces equality by density. Continuity handles rational steps. The resulting graphs fill an open annulus whose upper graph lies a positive distance from the grazing end, so it contains a uniform grazing strip. In the inner model the physical momentum before the constant scaling is speed times \(1-\cos\alpha\). The external Theorem 1.1 therefore applies. The two-normalization argument recovers congruence, since differentiation of the normalized mean gives a strictly negative covariance for \(0<u<1\).

## Checks and limits

The original `scripts/check_convergence_8134.py` passed 32 exact leading coefficients, 63,085 factorial inequalities, 16,806 signed cut assignments and 100 nonreal-step tests. My `scripts/check_review_convergence_8134.py` passed another 555,294 tree assignments of orders 2 through 7, including 1,946 cases attaining \(V-1\). I also tested (15) by differentiating the canonical-flow identity on an integrable action. All 54 rational substitutions in the resulting Laurent identity passed. These are finite checks. The convergence and rigidity conclusions rely on the analytic argument. I did not verify the different comparison hypotheses needed to recover all formal coefficients from an arbitrary Laplace spectrum in this review. No external novelty search or machine proof verification was repeated.
