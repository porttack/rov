#!/usr/bin/env python3
"""Make rov2027/land.js (coastlines for the Hurricane Map Tool) from Natural Earth.

Source: Natural Earth 1:50m land (public domain), https://www.naturalearthdata.com
Usage: python3 -I tools/build_landmap.py ne_50m_land.geojson rov2027/land.js
Outer rings only (lakes are skipped), simplified to 0.02 degrees, two decimals.

Detail for the places the tool zooms into, from the 1:10m land and minor islands (also public domain):
  python3 -I tools/build_landmap.py --detail ne_10m_land.geojson ne_10m_minor_islands.geojson rov2027/land-detail.js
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

# [west, south, east, north]. Each holds one of the practice hurricane areas with room to pan.
BOXES = [[-163, 13, -149, 25], [-111, 12, -96, 23], [-100, 22, -68, 40], [116, 9, 129, 23], [127, 26, 143, 38], [-86, 13, -69, 25]]

def clip(r, box):
    w, s, e, n = box
    for axis, lim, sign in ((0, w, 1), (0, e, -1), (1, s, 1), (1, n, -1)):
        inside = lambda p: (p[axis] - lim) * sign >= 0
        out = []
        for a, b in zip([r[-1]] + r[:-1], r):
            if inside(a) != inside(b):
                f = (lim - a[axis]) / (b[axis] - a[axis])
                out.append((a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])))
            if inside(b): out.append(b)
        r = out
        if not r: break
    return r

def detail(sources, out):
    outer = []
    for src in sources:
        for f in json.load(open(src))['features']:
            g = f['geometry']
            for poly in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']):
                outer.append([tuple(p[:2]) for p in poly[0]])
    regions = []
    for box in BOXES:
        rings = []
        for r in outer:
            r = clip(r, box)
            if len(r) < 4 or area(r) < 0.00002: continue
            far = max(range(len(r)), key=lambda i: (r[i][0] - r[0][0]) ** 2 + (r[i][1] - r[0][1]) ** 2)
            s = dp(r[:far + 1], 0.003)[:-1] + dp(r[far:] + r[:1], 0.003)[:-1]
            if len(s) < 3: continue
            flat = []
            for x, y in s: flat += [round(x, 3), round(y, 3)]
            rings.append(flat)
        regions.append({'box': box, 'rings': rings})
        print(box, len(rings), 'rings', sum(len(r) // 2 for r in rings), 'points')
    js = "// Coastlines: Natural Earth 1:10m land and minor islands, public domain. Made by tools/build_landmap.py.\n" \
         "window.LAND_DETAIL=" + json.dumps(regions, separators=(',', ':')) + ";\n"
    open(out, 'w').write(js)
    print(len(js) // 1024, 'KB')

if sys.argv[1] == '--detail':
    detail(sys.argv[2:-1], sys.argv[-1])
    sys.exit()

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
