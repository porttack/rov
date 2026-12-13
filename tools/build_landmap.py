#!/usr/bin/env python3
"""Make rov2027/land.js (coastlines for the Hurricane Map Tool) from Natural Earth.

Source: Natural Earth 1:50m land (public domain), https://www.naturalearthdata.com
Usage: python3 -I tools/build_landmap.py ne_50m_land.geojson rov2027/land.js
Outer rings only (lakes are skipped), simplified to 0.02 degrees, two decimals.
"""
import json, sys

TOL = 0.02          # degrees, Douglas-Peucker
MIN_AREA = 0.004    # square degrees; smaller islands are dropped

def dp(pts, tol):
    if len(pts) < 3: return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        (x1, y1), (x2, y2) = pts[a], pts[b]
        dx, dy = x2 - x1, y2 - y1
        n = (dx * dx + dy * dy) ** 0.5 or 1e-12
        best, bi = -1, a
        for i in range(a + 1, b):
            d = abs(dy * (pts[i][0] - x1) - dx * (pts[i][1] - y1)) / n
            if d > best: best, bi = d, i
        if best > tol:
            keep[bi] = True; stack += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]

def area(r):
    return abs(sum(r[i][0] * r[i - 1][1] - r[i - 1][0] * r[i][1] for i in range(len(r)))) / 2

src, out = sys.argv[1], sys.argv[2]
rings = []
for f in json.load(open(src))['features']:
    g = f['geometry']
    polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for poly in polys:
        r = poly[0]
        if area(r) < MIN_AREA: continue
        r = [tuple(p[:2]) for p in r]
        # a closed ring has first == last, which breaks Douglas-Peucker: split at the farthest point
        far = max(range(len(r)), key=lambda i: (r[i][0] - r[0][0]) ** 2 + (r[i][1] - r[0][1]) ** 2)
        s = dp(r[:far + 1], TOL)[:-1] + dp(r[far:], TOL)
        if len(s) < 4: continue
        flat = []
        for x, y in s: flat += [round(x, 2), round(y, 2)]
        rings.append(flat)
js = "// Coastlines: Natural Earth 1:50m land, public domain. Made by tools/build_landmap.py.\n" \
     "window.LAND=" + json.dumps(rings, separators=(',', ':')) + ";\n"
open(out, 'w').write(js)
print(len(rings), 'rings', sum(len(r) // 2 for r in rings), 'points', len(js) // 1024, 'KB')
