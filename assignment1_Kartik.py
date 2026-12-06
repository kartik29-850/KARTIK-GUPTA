"""UCS751 Assignment 1 - numerical verification of all hand calculations.
Name: Kartik | Roll No: 102303923
Run: python3 assignment1.py
"""
import math

print("=== Q1: single-server FIFO queue ===")
iat = [0, 3, 2, 5, 1, 4, 6, 2]
svc = [4, 5, 3, 2, 6, 3, 4, 3]
arr, t = [], 0
for x in iat:
    t += x
    arr.append(t)
free = 0
rows = []
for i, (a, s) in enumerate(zip(arr, svc), 1):
    start = max(a, free)
    idle = start - free if i > 1 else a - 0
    end = start + s
    rows.append((i, a, s, start, end, start - a, end - a, idle))
    free = end
print("Cust Arr Svc Start End Wait TimeInSys Idle")
for r in rows:
    print(*r)
n = len(rows)
W = sum(r[5] for r in rows); T = sum(r[6] for r in rows)
print("avg wait =", W / n, "| P(wait) =", sum(1 for r in rows if r[5] > 0), "/", n,
      "| avg time in system =", T / n, "| utilisation =", sum(svc) / rows[-1][4])

print("\n=== Q2: LCG X(n+1)=(9X+5) mod 16, X0=3 ===")
m, a, c, x = 16, 9, 5, 3
xs, rs = [], []
for _ in range(8):
    x = (a * x + c) % m
    xs.append(x); rs.append(round(x / m, 4))
print("X:", xs); print("R:", rs)
seen, y = set(), 3
while y not in seen:
    seen.add(y); y = (a * y + c) % m
print("period =", len(seen))
r5 = sorted(rs[:5]); N = 5
dplus = max((i + 1) / N - r for i, r in enumerate(r5))
dminus = max(r - i / N for i, r in enumerate(r5))
print("sorted:", r5, "D+ =", dplus, "D- =", dminus, "D =", max(dplus, dminus), "(crit 0.565)")

print("\n=== Q3: variate generation ===")
U = [0.20, 0.75, 0.40, 0.85, 0.15]
print("Exp(mean 5):", [round(-5 * math.log(1 - u), 4) for u in U[:3]])
u4, u5 = U[3], U[4]
print("Composition: U4 =", u4, "->", "uniform[2,6]" if u4 <= 0.65 else "exponential(mean 10)",
      "->", round(-10 * math.log(1 - u5), 4), "(or", round(2 + 4 * u5, 4), "if uniform branch)")
print("A-R f=3x^2, g=1: c =", 3, "; expected trials =", 3, "; uniforms per variate =", 6)

print("\n=== Q4c: Rule 90, 9 cells periodic ===")
g = [0, 0, 0, 0, 1, 0, 0, 0, 0]
print(0, g)
for t in range(1, 4):
    g = [g[(i - 1) % 9] ^ g[(i + 1) % 9] for i in range(9)]
    print(t, g)

print("\n=== Q5a: number of runs ===")
z, s, E = 1.96, 620, 80
nreq = (z * s / E) ** 2
print("n =", nreq, "-> ", math.ceil(nreq), "runs; extra beyond pilot:", math.ceil(nreq) - 40)
print("with t(39,0.975)=2.023:", (2.023 * s / E) ** 2)
