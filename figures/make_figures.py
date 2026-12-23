#!/usr/bin/env python3
"""Draw the #101 witness configurations as SVG.
Coordinates: the same real embedding used by verify.py (first real root found by its grid scan).
Lines drawn are exactly the lines through 4 points; the 4-line count is rechecked against t4."""
import json, os, sys, math
from fractions import Fraction as Fr
from itertools import combinations
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
import verify

IMPROVED = [28,29,30,31,32,33,34,35,36,37,38,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60]

def poly_at(c, r):
    v = 0.0
    for a in reversed(c):
        v = v * r + a
    return v

def load(n):
    w = json.load(open(os.path.join(ROOT, "witnesses", f"{n}.json")))
    f = w["minpoly_low_to_high"]
    lo, hi = verify.realroot(f)
    r = float(Fr(lo + hi, 2) / (1 << verify.BITS))
    pts = []
    for p in w["points"]:
        X, Y, W = (poly_at(c, r) for c in p)
        pts.append((X / W, Y / W))
    d = len(f) - 1
    S = 1 << verify.BITS
    pw = [(S, S)]
    for i in range(1, d):
        c = [a * b for a in pw[-1] for b in (lo, hi)]
        pw.append((min(c) // S, max(c) // S + 1))
    def zero(g):
        if not any(g):
            return True
        a = sum(c * (p[0] if c > 0 else p[1]) for c, p in zip(g, pw))
        b = sum(c * (p[1] if c > 0 else p[0]) for c, p in zip(g, pw))
        if a > 0 or b < 0:
            return False
        raise SystemExit("undecided")
    sub = lambda a, b: [x - y for x, y in zip(a, b)]
    def cross(u, v):
        m = lambda x, y: verify.mul(x, y, f)
        return [sub(m(u[1], v[2]), m(u[2], v[1])), sub(m(u[2], v[0]), m(u[0], v[2])), sub(m(u[0], v[1]), m(u[1], v[0]))]
    P = w["points"]; lines = []; done = set()
    for i, j in combinations(range(n), 2):
        if (i, j) in done:
            continue
        L = cross(P[i], P[j]); on = []
        for k in range(n):
            s = [0] * d
            for a, b in zip(L, P[k]):
                s = [x + y for x, y in zip(s, verify.mul(a, b, f))]
            if zero(s):
                on.append(k)
        done.update(combinations(on, 2))
        if len(on) == 4:
            lines.append(on)
    assert len(lines) == w["t4"], (n, len(lines), w["t4"])
    return pts, lines, w["t4"]

def projective_spread(pts, lines):
    """Optional projective change of view. Straight lines stay straight, so incidences are unchanged.
    Picks the view in which the points are most evenly spread (largest minimum separation),
    and keeps the plain view unless the new one is clearly better."""
    import math
    cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
    q = [(x - cx, y - cy) for x, y in pts]
    rad = sorted(math.hypot(x, y) for x, y in q)
    scale0 = rad[len(rad) // 2] or 1.0
    q = [(x / scale0, y / scale0) for x, y in q]

    def score(v):
        xs = [a for a, b in v]; ys = [b for a, b in v]
        sx = max(xs) - min(xs); sy = max(ys) - min(ys)
        if sx <= 0 or sy <= 0:
            return -1
        k = 1.0 / max(sx, sy)
        v = [(a * k, b * k) for a, b in v]
        best = min(math.dist(v[i], v[j]) for i in range(len(v)) for j in range(i + 1, len(v)))
        # mild penalty for very skinny pictures
        return best * (min(sx, sy) / max(sx, sy)) ** 0.25

    def apply(g, h):
        out = []
        ws = []
        for x, y in q:
            w = 1 + g * x + h * y
            ws.append(w)
            if abs(w) < 1e-9:
                return None
            out.append((x / w, y / w))
        if not (all(w > 0 for w in ws) or all(w < 0 for w in ws)):
            return None  # the line at infinity would pass through the picture
        return out

    base = score(q)
    best = (base, 0.0, 0.0, q)
    for ig in range(-60, 61):
        for ih in range(-60, 61):
            g, h = ig * 0.05, ih * 0.05
            v = apply(g, h)
            if v is None:
                continue
            sc = score(v)
            if sc > best[0]:
                best = (sc, g, h, v)
    # local refinement
    step = 0.025
    for _ in range(6):
        improved = False
        for dg in (-step, 0, step):
            for dh in (-step, 0, step):
                g, h = best[1] + dg, best[2] + dh
                v = apply(g, h)
                if v is None:
                    continue
                sc = score(v)
                if sc > best[0] * 1.0001:
                    best = (sc, g, h, v); improved = True
        if not improved:
            step /= 2
    if best[0] > base * 1.15:
        return best[3], True
    return q, False

def _panel(pts, lines, X, Y, x0, y0, x1, y1, r):
    """Lines and points of one panel, clipped to the rectangle (x0,y0)-(x1,y1) in pixels."""
    out = [f'<clipPath id="c{int(x0)}_{int(y0)}"><rect x="{x0:.1f}" y="{y0:.1f}" width="{x1-x0:.1f}" height="{y1-y0:.1f}"/></clipPath>',
           f'<g clip-path="url(#c{int(x0)}_{int(y0)})">']
    for on in lines:
        q = [pts[k] for k in on]
        a, b = max(combinations(q, 2), key=lambda ab: (ab[0][0] - ab[1][0]) ** 2 + (ab[0][1] - ab[1][1]) ** 2)
        # extend slightly past the outer points so the line visibly passes through them
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = (dx * dx + dy * dy) ** 0.5 or 1
        ax, ay, bx, by = X(a[0]), Y(a[1]), X(b[0]), Y(b[1])
        pdx, pdy = bx - ax, by - ay
        PL = (pdx * pdx + pdy * pdy) ** 0.5 or 1
        e = min(8.0, 0.03 * PL)
        out.append(f'<line x1="{ax - pdx/PL*e:.2f}" y1="{ay - pdy/PL*e:.2f}" x2="{bx + pdx/PL*e:.2f}" y2="{by + pdy/PL*e:.2f}" stroke="#9aa3ad" stroke-width="1.2"/>')
    for x, y in pts:
        out.append(f'<circle cx="{X(x):.2f}" cy="{Y(y):.2f}" r="{r}" fill="#111111"/>')
    out.append("</g>")
    return out

def dense_core(pts):
    """If most points sit in a small part of the picture, return the indices of that core."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    span = max(max(xs) - min(xs), max(ys) - min(ys)) or 1
    best, centre = 0, None
    for p in pts:
        c = sum(1 for q in pts if math.dist(p, q) < 0.15 * span)
        if c > best:
            best, centre = c, p
    if best < 0.6 * len(pts):
        return None
    # grow the core: all points within a radius that contains the dense group, then a margin
    ds = sorted(math.dist(centre, q) for q in pts)
    rad = ds[best - 1]
    core = [i for i, q in enumerate(pts) if math.dist(centre, q) <= rad * 1.6]
    if len(core) >= len(pts):
        return None
    return core

def svg(n, pts, lines, t4, moved):
    import math as _m
    core = dense_core(pts)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
    PW = 860; pad = 40; top = 70
    sx = (maxx - minx) or 1; sy = (maxy - miny) or 1
    scale = (PW - 2 * pad) / max(sx, sy)
    PH = sy * scale + 2 * pad
    def X(x): return pad + (x - minx) * scale + ((PW - 2 * pad) - sx * scale) / 2
    def Y(y): return top + pad + (maxy - y) * scale
    note = " (projective view: lines stay straight, so the lines shown are the same)" if moved else ""
    W = PW if core is None else 2 * PW
    H = int(top + PH + 30)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           '<rect width="100%" height="100%" fill="white"/>',
           f'<text x="{W/2}" y="32" font-family="sans-serif" font-size="24" text-anchor="middle">{n} points, {t4} lines through exactly 4 points, no 5 collinear</text>',
           f'<text x="{W/2}" y="56" font-family="sans-serif" font-size="15" text-anchor="middle" fill="#555">Txena, Erdős problem #101{note}</text>']
    out += _panel(pts, lines, X, Y, 0, top, PW, top + PH, 6)
    if core is not None:
        cx = [pts[i][0] for i in core]; cy = [pts[i][1] for i in core]
        cminx, cmaxx, cminy, cmaxy = min(cx), max(cx), min(cy), max(cy)
        csx = (cmaxx - cminx) or 1; csy = (cmaxy - cminy) or 1
        cscale = (PW - 2 * pad) / max(csx, csy) * 0.92
        def X2(x): return PW + PW / 2 + (x - (cminx + cmaxx) / 2) * cscale
        def Y2(y): return top + PH / 2 - (y - (cminy + cmaxy) / 2) * cscale
        out.append(f'<line x1="{PW}" y1="{top}" x2="{PW}" y2="{top+PH:.1f}" stroke="#dddddd" stroke-width="1"/>')
        out += _panel(pts, lines, X2, Y2, PW, top, 2 * PW, top + PH, 6)
        # mark the zoomed region on the left panel
        bx0, bx1 = X(cminx), X(cmaxx); by0, by1 = Y(cmaxy), Y(cminy)
        mx = 0.04 * max(bx1 - bx0, by1 - by0) + 6
        out.append(f'<rect x="{bx0-mx:.1f}" y="{by0-mx:.1f}" width="{bx1-bx0+2*mx:.1f}" height="{by1-by0+2*mx:.1f}" fill="none" stroke="#c0392b" stroke-width="1.5" stroke-dasharray="6 4"/>')
        out.append(f'<text x="{PW/2}" y="{top+PH+22:.1f}" font-family="sans-serif" font-size="16" text-anchor="middle" fill="#555">all {n} points</text>')
        out.append(f'<text x="{PW+PW/2}" y="{top+PH+22:.1f}" font-family="sans-serif" font-size="16" text-anchor="middle" fill="#555">zoom of the dashed box ({len(core)} points)</text>')
    out.append("</svg>")
    return "\n".join(out)

if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or IMPROVED
    for n in ns:
        pts, lines, t4 = load(n)
        pts, moved = projective_spread(pts, lines)
        open(os.path.join(HERE, f"n{n}.svg"), "w").write(svg(n, pts, lines, t4, moved))
        print(f"n={n} points={len(pts)} four_lines={len(lines)} projective_view={moved}")
