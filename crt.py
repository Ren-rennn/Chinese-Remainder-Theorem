from itertools import combinations
from math import gcd


def egcd(u, v):
    if v == 0:
        return (u, 1, 0) if u >= 0 else (-u, -1, 0)
    g, x1, y1 = egcd(v, u % v)
    return g, y1, x1 - (u // v) * y1


def to_int(s):
    try:
        return int(str(s).strip())
    except ValueError:
        return None


def solve_crt(raw_r, raw_m):
    if not isinstance(raw_r, list) or not isinstance(raw_m, list) or len(raw_r) != len(raw_m) or len(raw_r) < 1:
        return {"result": "Invalid input", "steps": "Please enter at least 1 congruence."}

    remainders, moduli = [], []
    for i, (rs, ms) in enumerate(zip(raw_r, raw_m), start=1):
        if str(rs).strip() == "" or str(ms).strip() == "":
            return {"result": "Missing input", "steps": f"Fill in both fields for equation {i}."}
        r, m = to_int(rs), to_int(ms)
        if r is None or m is None or m <= 0:
            return {"result": "Invalid input", "steps": f"Equation {i}: enter valid integers with m > 0."}
        remainders.append(r % m)
        moduli.append(m)

    lines = ["System of Congruences:"]
    for i, (r, m) in enumerate(zip(remainders, moduli), start=1):
        lines.append(f"  Eq {i}: x ≡ {r} (mod {m})")

    if len(moduli) == 1:
        x, M = remainders[0], moduli[0]
        return {"result": f"x ≡ {x} (mod {M})", "steps": "\n".join(lines)}

    coprime = all(gcd(a, b) == 1 for a, b in combinations(moduli, 2))

    if coprime:
        M = 1
        for m in moduli:
            M *= m
        lines.append(f"\nStep 1: Moduli are pairwise coprime.")
        lines.append(f"Step 2: M = {' × '.join(map(str, moduli))} = {M}")
        lines.append("\nStep 3: Extended Euclid pieces (rᵢ × Mᵢ × yᵢ):")
        total = 0
        for i, (r, m) in enumerate(zip(remainders, moduli), start=1):
            Mi = M // m
            _, y, _ = egcd(Mi % m, m)
            y %= m
            piece = r * Mi * y
            total += piece
            lines.append(f"  Eq {i}: M{i} = {Mi}, inv({Mi} mod {m}) = {y} → {r} × {Mi} × {y} = {piece}")
        x = total % M
        lines.append(f"\nStep 4: {total} mod {M} = {x}")
    else:
        a1, n1 = remainders[0], moduli[0]
        lines.append("\nNon-coprime moduli detected — merging pairwise:")
        lines.append(f"  Start: x ≡ {a1} (mod {n1})")
        for a2, n2 in zip(remainders[1:], moduli[1:]):
            g, p, _ = egcd(n1, n2)
            diff = a2 - a1
            if diff % g != 0:
                lines.append(f"  GCD({n1}, {n2}) = {g} does not divide {diff} → No solution.")
                return {"result": "No solution", "steps": "\n".join(lines)}
            lcm = (n1 // g) * n2
            k = ((diff // g) * p) % (n2 // g)
            a1 = (a1 + n1 * k) % lcm
            n1 = lcm
            lines.append(f"  Merged: x ≡ {a1} (mod {n1})")
        x, M = a1, n1

    lines.append("\nVerification:")
    for i, (r, m) in enumerate(zip(remainders, moduli), start=1):
        lines.append(f"  Eq {i}: {x} mod {m} = {x % m} (expected {r})")

    return {"result": f"x ≡ {x} (mod {M})", "steps": "\n".join(lines)}