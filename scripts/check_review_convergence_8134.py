"""Independent tree bounds and exact second variation under canonical conjugacy."""
from fractions import Fraction
from itertools import product


def check_cuts():
    tested = 0
    equality = 0
    for size in range(2, 8):
        tuples = []
        for values in product((-1, 0, 1), repeat=size-1):
            masses = (0, *values, -sum(values))
            total = sum(x for x in masses if x > 0)
            if total:
                tuples.append((masses, total))
        # Increasing parent labels represent every tree up to relabeling.
        for parent in product(*(range(1, i) for i in range(2, size+1))):
            degrees = [0]*(size+1)
            for i, prev in enumerate(parent, 2):
                degrees[i] += 1
                degrees[prev] += 1
            required = [i for i in range(1, size+1) if degrees[i] < 3]
            optional = [i for i in range(1, size+1) if degrees[i] >= 3]
            for masses, total in tuples:
                # Degree-one and degree-two vertices must carry shape inputs
                # after suppression of the empty degree-two root.
                active = len(required) + sum(masses[i] != 0 for i in optional)
                below = list(masses)
                large = 0
                for i in range(size, 1, -1):
                    large += 2*abs(below[i]) > total
                    below[parent[i-2]] += below[i]
                assert large < active
                equality += large == active-1
                tested += 1
    print("Tree assignments", tested, "sharp cases", equality)


def check_canonical_change():
    # A time-lambda canonical transformation of the integrable action
    # has f1 = chi(x+w,t)-chi(x,t) at t=g'(w).
    # Use a formal Fourier generator z, with z' = a*z. The identities
    # are polynomial in a, so a need not be imaginary for this check.
    modes = tuple(range(-5, 0)) + tuple(range(1, 6))
    trials = 0
    for z, a, t, g2 in product((Fraction(2,3), Fraction(-4,3), Fraction(3,7)),
                              (1, -2), (-1, 2, 3), (1, 3, -5)):
        chi = {k: k*k*t+(2+k)*t*t+3 for k in modes}
        chi_t = {k: k*k+2*(2+k)*t for k in modes}
        mean2 = 0
        forcing = {}
        for k in modes:
            dx = k*a*(z**k-1)*chi[k]
            dw = k*a*z**k*chi[k]+(z**k-1)*g2*chi_t[k]
            # Differentiate chi(X,T)-chi(x,t) along the canonical flow.
            mean2 += z**(-k)*chi_t[-k]*dw - chi_t[-k]*(dw-dx)
            forcing[k] = dx+(z**(-k)-1)*dw
        rhs = sum(forcing[k]*forcing[-k]/((z**k-1)*(z**(-k)-1)) for k in modes)
        assert g2*mean2 == rhs
        trials += 1
    print("Exact canonical second variations", trials)


if __name__ == "__main__":
    check_cuts()
    check_canonical_change()
