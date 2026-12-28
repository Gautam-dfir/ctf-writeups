import re
from zipfile import ZipFile

from sympy import Matrix, Poly, ZZ, symbols
import sympy.polys.matrices.lll as sympy_lll

# Keep LLL rounding exact for large integers.
sympy_lll.mfloor = lambda value: value.numerator // value.denominator

with ZipFile("02-half-a-key.zip") as archive:
    backup = archive.read("backup.txt")

params = {
    key.decode(): int(value)
    for key, value in re.findall(rb"^(\w+)\s*=\s*(\d+)", backup, re.M)
}

N, e, c = (params[key] for key in ("N", "e", "c"))
p_high = params["p_high"]
bound = 1 << params["unknown_low_bits"]
x = symbols("x")
f = x + p_high


def recover_prime():
    for m in (2, 3, 4):
        # Each polynomial evaluates to a multiple of p**m
        # at x = low, because f(low) = p and p divides N.
        polynomials = [N ** (m - i) * f**i for i in range(m)]
        polynomials += [x**i * f**m for i in range(m)]

        dimension = len(polynomials)
        basis = Matrix([
            [poly.nth(j) * bound**j for j in range(dimension)]
            for poly in (Poly(g, x) for g in polynomials)
        ])

        for row in basis.lll().tolist():
            coefficients = [value // bound**j for j, value in enumerate(row)]
            reduced = Poly.from_list(coefficients[::-1], x, domain=ZZ)

            for low in reduced.ground_roots():
                if low.is_Integer and 0 <= low < bound:
                    p = p_high + int(low)
                    if 1 < p < N and N % p == 0:
                        return p

    raise ValueError("Could not recover the missing bits")


p = recover_prime()
q = N // p
d = pow(e, -1, (p - 1) * (q - 1))
message = pow(c, d, N)

assert pow(message, e, N) == c
print(message.to_bytes((message.bit_length() + 7) // 8, "big").decode())
