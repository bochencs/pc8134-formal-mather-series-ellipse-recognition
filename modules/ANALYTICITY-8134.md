# Analytic regularity from bounded growth of the formal length coefficients

This note addresses both models in [PC-8134](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8134), each separately.

**Theorem.** For a smooth planar convex body of everywhere positive curvature, convergence at zero of the formal Mather series in either length model implies that the boundary is real analytic. In fact it is enough that the normalized coefficients \(F_k\) below satisfy
\[
                    |F_k|\le C^{k+1}(k!)^2.                    \tag{1}
\]
No regularity of the actual Mather function away from zero is assumed.

A fixed-order curvature hierarchy gives compactness for fixed data. The [inner hierarchy](HIERARCHY-8134.md) and [outer calculation](ROUND-8134.md) give the leading constants used here. In order to get analytic bounds, uniform control of the remainder as the order tends to infinity is necessary. In particular, a fixed exponential loss in the order in front of a near-leading derivative would be too large. The proof below controls the precise frequency scale at the first poles and counts the edges of a tree whose divisors can approach those poles simultaneously.

## 1. A fixed profile and two kinds of input

Use normalized averages on a circle of period \(2\pi\). In normal angle \(\theta\), let \(r\) be the radius of curvature, \(c=\langle r^{1/3}\rangle_\theta\), \(dx/d\theta=r^{1/3}/c\), and set
\[
        p(x)=\log\theta'(x),\qquad b(x)=\exp(2p(x)).
\]
The speed in \(x\) is \(c^3e^{-2p}\). In the inner model use the forward arc length minus the chord. In the outer-length model use the two distances to the tangent intersection minus the forward arc. Denote either signed increment divided by \(c^3\) by \(D(x,x+d)\). Continue at small negative \(d\) by antisymmetry. The formal stationary value for a step \(s\), divided by \(s^3\), is \(\sum_{k\ge0} F_k s^{2k}\). This removes the known signed perimeter term and the factor \(c^3s^3\) from the formal action. For the identification with the one-turn extremal values see the inner hierarchy and §2 of [the outer calculation](PROOF-8134.md).

Write \(D=d^3\mathcal D\). A useful property is
\[
    \mathcal D(x,d)=\mathcal H\big(
              [t\mapsto p(x+td)-p(x)],\,d^2 b(x)\big).          \tag{2}
\]
Here \(\mathcal H\) is analytic on a ball about zero in \(C([0,1],\mathbb C)\times\mathbb C\) with the sup norm, and \(\mathcal H(0,0)=A\), where \(A=1/24\) inside and \(A=1/12\) outside. In applying (2) to a smooth input we mean its Taylor series at \(d=0\), or its real formula for sufficiently small \(d\).

Indeed, call the two arguments \(w(t),v\) and put
\(I_{\alpha\beta}=\int_\alpha^\beta e^{w(t)}dt\).
In the inner case write
\[
   P=\int_0^1e^{-2w(t)}dt,\qquad
   Q^2=\int_0^1\!\int_0^1 e^{-2w(t)-2w(u)}
                         \cos(\sqrt v\, I_{tu})\,dt\,du .
\]
The quotient \((P-Q)/v\), with the positive square root near one and the removable value at zero, gives \(\mathcal H\). In the outer case use (3) of the [round calculation](ROUND-8134.md). This gives
\[
   \mathcal H(w,v)=\int_0^1 e^{-2w(t)}
     \frac{\cos(\sqrt v\,(I_{0t}-I_{01}/2))/\cos(\sqrt v\, I_{01}/2)-1}
          {v}\,dt .
\]
Both expressions have the asserted analyticity. A further cancellation will matter. The linear derivative of \(\mathcal H\) in \(w\) at zero annihilates \(t\mapsto t\). Indeed \(D(x,x+d)=-D(x+d,x)\) and its cubic coefficient is constant. Hence its fourth coefficient is zero, and by (2) that coefficient is the indicated derivative times \(p'(x)\). This calculation is local, or follows by testing at a point of any noncircular table with \(p'(x)\ne0\).

Expand the right side of (2) with \(p\) and \(b\) as separate inputs. A single input is a Fourier coefficient \(p_n\) or \(b_n\). Terms from \(p\) carry a factor \(\exp(intd)-1\). In particular their zero modes do not occur. Terms from \(b\) carry \(d^2\). With a fixed frequency scale \(L\ge1\) bounding every \(|n|\), a monomial of \(m\ge1\) inputs, on \(|d|\le 20/L\), is bounded after removing its Fourier character in \(x\) by
\[
            C^m \prod_{p\ {\rm inputs}} (|n|/L)^{a_i}|p_n|
                   \prod_{b\ {\rm inputs}} L^{-2}|b_n| .       \tag{3}
\]
Here \(a_i=1\), except that \(a_i=2\) if the only input to this monomial is a single \(p_n\). The latter is the linear cancellation just proved. The bound follows by the exponential series and the analytic Taylor multilinear bound \(C^m\) for \(\mathcal H\). For that bound one may polarize a scalar Cauchy estimate, losing at most \(m^m/m!\). We use ordered multilinear sums, with no extra permutation factorial. The same bound holds for \(d\partial_d\) on a smaller disk. The order of vanishing of the monomial at zero is at least its weight \(\sum a_i+2\#b\).

## 2. Density expansion and the inverse on each edge

Write \(1+h(x)\) for the density, the derivative of the inverse of the stationary lift. Thus \(\langle h\rangle=0\). The displacement \(d\) solves
\[
           s=d(1+H(x,d)),\qquad
                 H(x,d)=\int_0^1 h(x+td)\,dt.
\]
The functional to stationarize is
\[
               \mathcal A(h,s)=s^{-3}
                          \langle(1+h(x))D(x,x+d)\rangle .     \tag{4}
\]
These are exactly the density variables of the inner hierarchy. At \(p=b=0\) in (2) the base increment is \(A d^3\), so \(h=0\) is stationary for all \(s\). Its Hessian on Fourier frequency \(n\ne0\) is
\[
                 6A\left(\frac{\sin(ns/2)}{ns/2}\right)^2 .   \tag{5}
\]
Indeed a density variation \(h\) gives the lift variation \(-\partial_x^{-1}h\), up to a constant. In the lift variable \(y=x+u\) the base functional is
\(A\langle(1+(u(x+s)-u(x))/s)^3\rangle\).
This proves (5), including its analytic extension at zero.

The coefficient of degree \(l\ge1\) in \(h\) in \(D(x,x+d)\) before the prefactor \(1+h\) is
\[
    \frac{(-1)^l}{l!}\partial_s^{l-1}
             \big(\partial_s D(x,x+s)\,s^l H(x,s)^l\big).       \tag{6}
\]
Use Lagrange inversion in the parameter multiplying \(h\), with \(d=s-dH(x,d)\). Formula (6) is valid also coefficientwise in the shape inputs. For \(l=0\) use \(D(x,x+s)\).

Consider a vertex from (4) with \(l\) density factors, including any factor from \(1+h\), and \(m\) shape inputs. Suppose the individual absolute frequencies of both kinds are at most \(L\). On \(|s|\le 2\pi/L\), its coefficient after averaging is bounded by (3) times \(C^{l+1}\), with the empty product convention at \(m=0\). To check this, first use the boundary \(|s|=2\pi/L\). Each density mode in \(H\) is bounded by a constant on \(|s|\le 10/L\). For (6) use a Cauchy circle of radius \(1/L\) at the boundary point, then the factor \(s^{-3}\) in (4). The \(l-1\) derivatives cost at most \((l-1)! L^{l-1}\), cancelled up to \(C^l\) by the factorial and the powers of \(1/L\). Use (3) for the shape factors and the same estimate for \(s\partial_s\mathcal D\). The singularity at zero is removable by (6), and the same vanishing order in \(s\) as in (3) persists. The maximum principle finishes the estimate. The coefficient vanishes unless the signed sum of frequencies at the vertex is zero. Varying a density factor for the projected Euler equation multiplies the count by at most \(l\), and omits the zero output frequency.

For clarity, expand the stationary value recursively. Solve the projected Euler equation by isolating the base linear part (5), moving all other terms to the right and applying its inverse. Substitute this expansion at every occurrence of \(h\) in (4). The base constant and zero linear term are separated. In each resulting ordered tree a vertex is a term of (4) or of its projected derivative. The edge above a differentiated vertex carries the inverse (5), at the signed frequency of the shape inputs below that edge. A zero frequency on an edge is omitted. Each nonroot vertex with no shape inputs has degree at least three in the underlying unrooted tree, because its constant and linear Euler terms have been removed. A root without inputs has degree at least two.

Let \(m\) now denote the total number of shape inputs and \(V\) the number of vertices with at least one input. The bound on vertex degrees shows there are at most \(2V\) vertices, including a possible degree-two root. For a fixed \(m\), the count of ordered tree types with their input positions and kinds, including the choices when differentiating, is at most \(C^m\). Indeed one has ordered rooted trees, weak compositions of \(m\) into the vertex slots, and at most exponential factors in the sum of vertex degrees and input counts. Frequencies on internal edges are determined by the leaves and vertex inputs. Thus no free frequency sums arise except the shape sums with total frequency zero. For the joint weight
\[
                  D_*=\sum_{p\ {\rm inputs}} a_i+2\#b
\]
we have \(2V\le D_*\le 2m\) and \(D_*\ge m\). Only \(D_*\le2k\) contributes to \(F_k\). This construction is formal in the step. Introducing separate scalar multipliers in (2) for the two types of input gives at each step order a polynomial also in those multipliers, because the base Hessian at \(s=0\) is constant and every shape vertex vanishes to at least second order. Hence setting the multipliers to one recovers (4) without assuming smallness of the profile.

## 3. Simultaneous near-resonances

For any tuple of signed frequencies \(n_i\) with zero sum and at least one nonzero entry, put
\[
                        L=\sum_{n_i>0} n_i=\frac12\sum_i |n_i|.
\]
Every edge frequency has absolute value at most \(L\), since it is a partial sum. Use the Cauchy circle
\[
                    |s|=\frac{2\pi}{L}(1-1/k),\qquad k\ge2.   \tag{7}
\]
Call an edge large if its absolute frequency exceeds \(L/2\). On every other edge the inverse in (5) is bounded by a constant. On a large edge it is bounded by
\[
                  C(k^{-1}+\operatorname{dist}(\arg s,\pi\mathbb Z))^{-2}
\]
by the two simple zeros of \(\sin z/z\) in \(|z|\le\pi\).

There is one point about the root. If it is a degree-two vertex with no shape inputs, its factor is a constant multiple of (5). The two adjacent inverse factors then reduce to one inverse, since their frequencies are opposite. Suppress this vertex for the following count. After this operation **there are at most \(V-1\) large edges**. To see it, orient each large cut toward the component whose signed sum exceeds \(L/2\). Two disjoint components cannot both have such a sum, since the total positive mass is \(L\). Also two disjoint components cannot both have sum below \(-L/2\). The positive sides of any two cuts are therefore nested. Indeed cuts of a tree are compatible, and the complementary negative sides must intersect as well. All large edges lie on one path. Every vertex on the minimal path containing them either carries shape input or has a branch off the path leading to a vertex with input. For interior vertices this follows from degree at least three when there is no input. It holds also for the endpoints by the same degree bound. Those branches are disjoint. Thus the path contains at most \(V\) vertices and the asserted edge bound follows.

If \(V\ge2\), the angular integral of the product of all inverse bounds on (7) is at most \(C^m k^{2V-3}\). Indeed for \(j\ge1\) large edges integrate \((k^{-1}+\theta)^{-2j}\) from zero to \(\pi/2\), obtaining at most \(k^{2j-1}\). For zero large edges the constant bound suffices, including when \(V=1\).

From the first two sections it follows that a tuple in \(F_k\) costs at most
\[
  C^m(2\pi)^{-2k}
        k^{\max(0,2V-3)} L^{2k-D_*}
                    \prod_{p\ {\rm inputs}} |n_i|^{a_i}|p_{n_i}|
                    \prod_{b\ {\rm inputs}} |b_{n_i}| .        \tag{8}
\]
We used \((1-1/k)^{-2k}\le16\). Factors exponential in \(m\) are harmless. The base \(2\pi\) in the exponential in \(k\) is important. If all frequencies are zero, only \(b_0\) can occur, only a single vertex can survive, and it contributes at most \(C_0^k\) to \(F_k\). The bounds concern formal coefficients for the given smooth inputs. At each fixed order the sums are absolutely convergent by rapid Fourier decay, so they also follow by approximating the inputs by trigonometric polynomials.

## 4. The leading square

The terms with exactly two \(p\) inputs and no \(b\) give precisely
\[
                      d_k\langle |p^{(k)}|^2\rangle .          \tag{9}
\]
Indeed, with no \(b\) every step power comes from a shift, so the degree of differentiation equals the step order. Equivalently each two-mode coefficient at frequencies \(n,-n\) depends only on \(ns\). A single \(p\) has zero mean contribution, and three or more factors do not affect the quadratic term of the highest differential degree. Each factor \(b\) uses up two step powers without differentiation. Consequently the leading constants are the ones computed at the circle in (H5) of the [direct hierarchy module](HIERARCHY-8134.md) and (4) of the [round calculation](ROUND-8134.md),
\[
 \begin{aligned}
 d_k^{\rm in}&=-\frac{9}{2^{2k+3}}[z^{2k+4}](1-z\cot z)^2,\\
 d_k^{\rm out}&=-\frac{9}{2^{2k+4}}[z^{2k+4}](z/\sin z-\cos z)^2 .
 \end{aligned}
\]
In particular for all sufficiently large \(k\),
\[
                            |d_k|\ge c_0 k(2\pi)^{-2k}.        \tag{10}
\]
Both squared functions have nearest poles at \(\pm\pi\), double with leading coefficient \(\pi^2\). Subtract their principal parts and use Cauchy on any fixed circle of radius between \(\pi\) and \(2\pi\) to obtain (10).

## 5. Factorial bounds for the remainder

All norms and Fourier coefficients use normalized measure. Fix \(J=8\) and put
\[
            M_j=R^{(j-J)_+}\frac{j!}{(j+1)^8},\qquad R\ge1 .
\]
We will prove \(\|p^{(j)}\|_2\le H M_j\) for all \(j\), with \(H\) and then \(R\) chosen large enough. Constants below can depend on \(H\) and on fixed low norms, never on \(R\) or on \(k\).

Suppose the estimate for \(p\) is known through order \(k-1\). Then
\[
                         \|b^{(j)}\|_2\le H' M_j
                               \qquad (j<k)                    \tag{11}
\]
with a fixed \(H'\) for all sufficiently large \(R\). Choose \(H'\) to cover \(j\le J\) and \(4H\|b\|_\infty\). Induct using \(b'=2p'b\). For order \(j>J\), the term \(2p^{(j)}b\) costs at most \(H'M_j/2\). For each remaining pair \(i,j-i\ge1\), put the smaller derivative in sup norm by one additional \(L^2\) derivative. The derivative orders used have combined power of \(R\) at most \(j-J-1\). Indeed if only one exceeds \(J\) it has order at most \(j-1\), and if both exceed \(J\) their total order is at most \(j+1\). The ratio of consecutive factorial weights is bounded below by a positive constant. After the binomial factor \(\binom{j-1}{i-1}\), the factorial and polynomial costs sum to at most \(C j!/(j+1)^8\), since the larger order is at least \(j/2\) and \(\sum_{a\ge1}(a+1)^{-7}<\infty\). The extra factor \(R^{-1}\) proves (11).

Take \(k\) sufficiently large and write
\[
                            Z=\max(1,\|p^{(k)}\|_2/(H M_k)).
\]
Consider a term of (8) other than (9). The case \(m=1\) has already been treated with all frequencies zero. For \(m=2\) at least one input is \(b\). Partition the indices by their signs, putting zeros in either group. Each group is nonempty. Split \(2k-D_*\) into two nonnegative integers \(s_+,s_-\) as equally as possible. Expand \(L^{s_+}\) by the multinomial formula in the positive frequencies and \(L^{s_-}\) in the absolute negative frequencies. Write \(t_i\ge0\) for the powers so assigned, with sum \(s_\pm\) in the respective group. Use \(a_i=0\) for \(b\) inputs in this section. The required derivative order at each slot is
\[
                            l_i=t_i+a_i.
\]
Select a slot of largest \(l_i\) in each group. In the sum over frequencies bound those two factors in \(\ell^2\). The remaining factors use \(\ell^1\), available by one additional \(L^2\) derivative and Cauchy–Schwarz. Indeed for each fixed choice of the remaining frequencies the two selected frequencies have fixed sum. This costs
\[
             C^m Z^2 R^{E}
                    \prod_i\frac{(l_i+\delta_i)!}
                                     {(l_i+\delta_i+1)^8},
            \quad E=\sum_i(l_i+\delta_i-J)_+,                  \tag{12}
\]
where \(\delta_i=0\) at the two selected slots and \(1\) elsewhere. To justify the orders, if \(D_*\ge4\) then \(s_\pm\le k-2\). For \(D_*=3\) every \(a_i\le1\) and \(s_\pm\le k-1\). The cases \(D_*=2\) are already excluded. In particular no selected \(b\) needs order \(k\). Every unselected \(l_i\) is at most \(k/2+2\), because another slot in the same group has at least that order and the two original exponents sum to at most \(k\). Thus only the two selected \(p\) slots can require the factor \(Z\).

The following slack estimate holds for all large \(k\),
\[
                            E\le 2(k-J)-m/4 .                  \tag{13}
\]
In fact \(\sum_i l_i=2k-2\#b\). Call a slot active if \(l_i+\delta_i>J\). If at most one slot is active, then \(E\le k-J\), sufficient since \(m\le2k\). If at least three slots are active, each active slot spends at least \(J-1\) powers out of the budget \(2k\), and each other slot spends at least one, since it either has a \(p\) derivative or uses the two powers for \(b\). The loss is at least \(3(J-1)+(m-3)\). If exactly two slots are active in the same group their orders before adding \(\delta_i\) sum to at most \(k+4\), sufficient again. If one is active in each group and either is unselected, that one has \(l_i=J\) since the selected slot of that group is inactive. Its contribution to \(E\) is one. Finally if both are selected, the loss is at least \(2J+(m-2)\), sufficient for \(m\ge3\). For \(m=2\) the \(b\) input gives two more lost powers. This proves (13).

To sum the remaining terms of (12), include the multinomial factors. In each group of total exponent \(s_\pm\), the factorial cost after division by \(\prod t_i!\) is bounded by
\[
              C^m\prod_i (t_i+1)^{a_i+\delta_i-8}.
\]
At its selected slot \(t_i+1\ge(s_\pm+1)/(3m)\). Sum independently in the other slots using the exponent at most \(-5\). The selected exponent is determined by the group sum. Including the choice of selected slot and its numerator \(s_\pm!\), this gives at most
\[
                         C^m s_\pm! (s_\pm+1)^{2-8}.
\]
The product over the two groups, compared with \((k!)^2/(k+1)^{16}\), costs at most \(C^m k^{4-D_*}\). Indeed \(s_++s_-=2k-D_*\), \(k!/s!\ge(k/\exp(1))^{k-s}\) for \(0\le s\le k\) by the geometric mean of the largest factors, and \((k+1)/(s_\pm+1)\le D_*+1\le2m+1\). There are at most \(2^m\) choices of sign groups.

Together with (8) and (10), the remaining power of \(k\) after division by \(|d_k|\) is at most
\[
                   \max(0,2V-3)+4-D_*-1\le0.
\]
For \(V\ge2\) use \(D_*\ge2V\), and for \(V=1\) use \(D_*\ge3\) in the terms under consideration. The result for all remainders, including the tree counts, is
\[
    |F_k-d_k\|p^{(k)}\|_2^2|
      \le C_0^k+ |d_k| Z^2 M_k^2
                            \sum_{m=2}^{2k} C_1^m R^{-m/4}.   \tag{14}
\]

## 6. Conclusion

Choose the starting order of induction large enough for (10) and the elementary estimates above. Fix \(H\ge1\) to cover all earlier derivative orders. Choose \(R\) sufficiently large for (11), and so the sum in (14) is at most \(H^2/4\). By (1), (10) and the definition of \(M_k\), increasing \(R\) further gives
\[
                          |F_k|+C_0^k\le |d_k| H^2 M_k^2/4
\]
throughout the induction range. This is possible uniformly since the starting order can be chosen larger than \(2J\). Equation (14) would contradict \(Z>1\). Thus the induction closes.

It follows that \(p\) is real analytic, by the derivative bounds and one-dimensional Sobolev embedding followed by Taylor's theorem. The relations \(\theta'=e^p\) and \(r=c^3e^{-3p}\) give analytic angle parametrizations and an analytic positively curved boundary. This proves the theorem.
