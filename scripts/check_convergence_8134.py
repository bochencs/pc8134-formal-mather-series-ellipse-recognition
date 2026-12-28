"""Independent checks for ANALYTICITY-8134 and CONVERGENCE-8134."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import factorial, pi


def mul(x, y):
    return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(len(x))]


def div(x, y):
    z = []
    for i in range(len(x)):
        z.append((x[i]-sum(y[j]*z[i-j] for j in range(1, i+1)))/y[0])
    return z


def check_density_hessians():
    # All lists represent even series in z=n*s. Compute from the arc and
    # tangent expressions directly, then compare to the circle-support formulas.
    m = 19
    c = [F((-1)**j, factorial(2*j)) for j in range(m)]
    c2 = [v/4**j for j, v in enumerate(c)]
    sinc = [c[j]/(2*j+1) for j in range(m)]
    sinc2 = [v/4**j for j, v in enumerate(sinc)]
    one = [F(1)]+[F(0)]*(m-1)
    # Linear shape term centred at s/2.
    linear = [c2[j]*(F(1, 8*(2*j+1))-F(3, 8*(2*j+3))) for j in range(m)]
    mixed = [x-y for x, y in zip(mul(c2, linear),
                               mul(sinc2, [(3+2*i)*v for i, v in enumerate(linear)]))]
    m2 = mul(div(mixed, sinc2), div(mixed, sinc2))
    inner = []
    outer = []
    for j in range(m):
        t = 2*j
        # Inner mean second coefficient of the numerator after dividing
        # the double integral by four. Integrate over the difference of endpoints.
        n2 = (5*one[j]+4*c[j]-8*sinc[j]+2*sinc[j]/(t+2))/(2*(t+3)*(t+4))
        inner.append(n2-one[j]/12+2*mul(linear, sinc2)[j]-2*m2[j])
        outer.append(one[j]/4+c[j]*(F(1, (t+2)*(t+3))
                          -F(4, (t+1)*(t+2)*(t+3)))/2-m2[j])
    assert inner[0] == outer[0] == 0
    x = [a-b for a,b in zip(one, div(c, sinc))]
    y = [a-b for a,b in zip(div(one, sinc), c)]
    di, do = mul(x, x), mul(y, y)
    for j in range(1, m-2):
        assert inner[j] == -9*di[j+2]/2**(2*j+3)
        assert outer[j] == -9*do[j+2]/2**(2*j+4)
    print(f"{2*(m-3)} exact density-to-support coefficients passed.")


def check_factorial_budget():
    # Attainable costs on one sign of the frequency tuple. An input has
    # (derivative order from the profile, weight in D_*).
    count = 0
    for k in (24, 32, 44, 64, 100, 211):
        for weight in range(3, 2*k+1):
            steps = [(2*k-weight)//2, (2*k-weight+1)//2]
            # Individual order check. For D_*=3 a single p can never
            # have weight two because every other vertex costs at least two.
            a = 1 if weight == 3 else 2
            assert steps[1]+a <= k
            assert steps[1]//2+2+1 < k
            for size in range((weight+1)//2, weight+1):
                target = F(2*(k-8))-F(size, 4)
                assert k-8+1 <= target
                if size >= 3:
                    assert 2*k-3*(8-1)-(size-3) <= target
                    assert 2*(k-8)-(size-2) <= target
                else:
                    assert 2*(k-8)-2 <= target
                assert k+4+2-16 <= target
                count += 1
    print(f"{count} factorial budgets passed.")


def check_oriented_cuts():
    # All signed masses on an eight-vertex tree with adjacent pure
    # trivalent vertices. Some cut frequencies vanish, which is harmless.
    count = 0
    for n in product(range(-3, 4), repeat=5):
        masses = (*n, -sum(n))
        vertices = sum(v != 0 for v in masses)
        if vertices < 2:
            continue
        # Four pure trivalent vertices on a chain, the ends have
        # two leaves, the other two have one leaf each.
        # Retain zero-mass leaves as vertices with input.
        L = sum(v for v in masses if v > 0)
        cuts = list(masses)+[sum(masses[:i]) for i in (2,3,4)]
        assert sum(2*abs(v)>L for v in cuts) <= 5
        count += 1
    print(f"{count} signed cut counts passed.")


def check_nonreal():
    count = 0
    for q in (3,5,9,23,41):
        for k in (q, 2*q, 5*q, -q, -3*q):
            t = 2*pi/q
            for dh in (2.e-5j, 3.e-6j):
                w = t+dh
                for a,b in ((.7+.2j, 1.1-.3j), (-.1+1.4j, -.4+.5j)):
                    plus = 1j*k*(a+b*dh)+(exp(-1j*k*w)-1)*b
                    minus = -1j*k*(a.conjugate()+b.conjugate()*dh)+(exp(1j*k*w)-1)*b.conjugate()
                    test = dh**2*plus*minus/((exp(1j*k*w)-1)*(exp(-1j*k*w)-1))
                    assert abs(test-abs(a)**2) <= 5*(abs(k*dh)**2+1.e-10)
                    count += 1
    print(f"{count} nonreal double-pole tests passed.")


if __name__ == "__main__":
    check_density_hessians()
    check_factorial_budget()
    check_oriented_cuts()
    check_nonreal()
