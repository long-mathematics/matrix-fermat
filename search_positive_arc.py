"""Search for totally positive points on x^p + y^p = 1 cut out by plane curves.

A curve G of degree a with contact >= k1 at (1,0), >= k2 at (0,1) and >= k3 at
(1:-1:0) meets F_p in p*a points, of which k1+k2+k3 sit at these rational points.
If the other m = p*a - k1 - k2 - k3 points all lie on the positive arc
A_p = {u,v > 0}, then every rational G close enough to G has the same property.
The residual divisor is then rational and totally positive, of degree m.

For each contact pattern we interpolate G through dim-1 chosen arc points, then
hill-climb those points to maximise the number of sign changes of G along A_p.
The output is the best "surplus" (crossings beyond the dim-1 guaranteed by
interpolation) compared with the surplus needed to reach m. Heuristic only:
failing to find a member does not prove that none exists.

Usage: python3 search_positive_arc.py p a [restarts] [steps]
"""
import itertools, sys
import numpy as np
from scipy.linalg import null_space

def constraints(a, k1, k2, k3):
    mon = [(i, j) for i in range(a + 1) for j in range(a + 1 - i)]
    rows = [[1.0 if mj == j else 0.0 for (mi, mj) in mon] for j in range(k1)]
    rows += [[1.0 if mi == i else 0.0 for (mi, mj) in mon] for i in range(k2)]
    rows += [[(-1.0) ** mj if mi + mj == a - l else 0.0 for (mi, mj) in mon] for l in range(k3)]
    return mon, (null_space(np.array(rows)) if rows else np.eye(len(mon)))

def basis_on_arc(p, th, mon, Nb):
    u, v = np.cos(th) ** (2 / p), np.sin(th) ** (2 / p)
    return np.stack([u ** i * v ** j for (i, j) in mon], 1) @ Nb

def crossings(g):
    tol = 1e-8 * np.max(np.abs(g))
    s = np.sign(np.where(np.abs(g) < tol, 0, g)); s = s[s != 0]
    return int(np.sum(s[1:] != s[:-1]))

def search(p, a, ks, restarts, steps, rng, M=20000):
    if any(k > a for k in ks):          # contact > a forces a tangent-line factor
        return None
    mon, Nb = constraints(a, *ks)
    dim = Nb.shape[1]
    if dim < 2:
        return None
    tau = np.linspace(0, 1, M)[1:-1]
    grid = basis_on_arc(p, np.pi / 2 * (0.5 - 0.5 * np.cos(np.pi * tau)), mon, Nb)
    score = lambda th: crossings(grid @ null_space(basis_on_arc(p, th, mon, Nb))[:, 0])
    best = -1
    for _ in range(restarts):
        th = np.sort(rng.uniform(0.02, np.pi / 2 - 0.02, dim - 1)); cur = score(th); sc = 0.2
        for _ in range(steps):
            t2 = np.clip(th + sc * rng.standard_normal(dim - 1), 1e-3, np.pi / 2 - 1e-3)
            n = score(t2)
            if n >= cur: th, cur = t2, n
            else: sc = max(sc * 0.98, 1e-3)
        best = max(best, cur)
    return best, dim - 1, p * a - sum(ks)

if __name__ == "__main__":
    p, a = int(sys.argv[1]), int(sys.argv[2])
    restarts = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    steps = int(sys.argv[4]) if len(sys.argv) > 4 else 150
    rng = np.random.default_rng(0)
    for ks in itertools.product(range(a + 1), repeat=3):
        if ks[0] > ks[1] or p * a - sum(ks) <= 0:
            continue
        r = search(p, a, ks, restarts, steps, rng)
        if r:
            b, guaranteed, m = r
            print(f"contacts {ks}: residual degree {m}, arc crossings {b}, "
                  f"surplus {b - guaranteed} (needed {m - guaranteed})"
                  + ("  <-- TOTALLY POSITIVE" if b >= m else ""), flush=True)
