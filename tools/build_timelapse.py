#!/usr/bin/env python3
"""Make the Hurricane Map Tool's timelapses of real storms.

Sources, all US government work:
- Pictures: NOAA GOES ABI full disk infrared (band 13), from NOAA's public archive
  (https://noaa-goes19.s3.amazonaws.com/ and its GOES-16 and GOES-18 siblings).
- Track, wind and pressure: NHC HURDAT2 best track (https://www.nhc.noaa.gov/data/hurdat/).
- Sea surface temperature: NOAA OISST v2.1 daily analysis, at the storm's position that day.

Needs h5py, numpy, pillow, fsspec, aiohttp and requests. Run from the repo root:
    python tools/build_timelapse.py [melissa milton kiko ian beryl]
It writes rov2027/storms/<storm>/NNN.webp and frames.js. Only the part of each
satellite file that covers the storm is downloaded.

Each picture is redrawn so that longitude runs evenly across and latitude evenly up,
matching the tool's flat map. The eye position is measured from the picture (center of
the warm spot inside the cold ring), and left empty when there is no clear spot. It is
used to check a student's reading. The data sheet is the official best track.
"""
import datetime as dt
import io
import json
import math
import os
import re
import sys
import urllib.request
from multiprocessing import Pool

import fsspec
import h5py
import numpy as np
from PIL import Image

STEP = 0.02                                   # degrees per pixel
HOURS = 114                                   # one picture an hour, and 20 data sheet readings 6 hours apart
HURDAT = 'https://www.nhc.noaa.gov/data/hurdat/'
ATLANTIC, PACIFIC = HURDAT + 'hurdat2-1851-2025-092326.txt', HURDAT + 'hurdat2-nepac-1949-2025-092926.txt'
OISST = 'https://www.ncei.noaa.gov/data/sea-surface-temperature-optimum-interpolation/v2.1/access/avhrr/'
STORMS = {
    'melissa': {'name': 'Hurricane Melissa, October 2025', 'id': 'AL132025', 'file': ATLANTIC,
                'sat': 'goes19', 'start': dt.datetime(2025, 10, 26, 0)},
    'milton': {'name': 'Hurricane Milton, October 2024', 'id': 'AL142024', 'file': ATLANTIC,
               'sat': 'goes16', 'start': dt.datetime(2024, 10, 6, 0)},
    'kiko': {'name': 'Hurricane Kiko, September 2025', 'id': 'EP112025', 'file': PACIFIC,
             'sat': 'goes18', 'start': dt.datetime(2025, 9, 3, 0)},
    'ian': {'name': 'Hurricane Ian, September 2022', 'id': 'AL092022', 'file': ATLANTIC,
            'sat': 'goes16', 'start': dt.datetime(2022, 9, 26, 0)},
    'beryl': {'name': 'Hurricane Beryl, July 2024', 'id': 'AL022024', 'file': ATLANTIC,
              'sat': 'goes16', 'start': dt.datetime(2024, 7, 1, 0)},
}
# cloud top temperature (kelvin) -> color
COLORS = [(180, (200, 200, 200)), (192, (20, 20, 20)), (200, (110, 0, 0)), (208, (225, 20, 10)),
          (218, (255, 150, 0)), (226, (250, 240, 40)), (235, (30, 200, 40)), (243, (20, 60, 200)),
          (252, (120, 215, 235)), (253, (205, 205, 205)), (285, (90, 90, 90)), (305, (30, 30, 30))]


def best_track(storm):
    """[(time, north, east, wind knots, pressure mb)] from HURDAT2."""
    out, mine = [], False
    for line in urllib.request.urlopen(storm['file']).read().decode().splitlines():
        c = [x.strip() for x in line.split(',')]
        if re.match(r'[A-Z]{2}\d{6}$', c[0]):
            mine = c[0] == storm['id']
        elif mine:
            deg = lambda v: float(v[:-1]) * (-1 if v[-1] in 'SW' else 1)
            out.append((dt.datetime.strptime(c[0] + c[1], '%Y%m%d%H%M'), deg(c[4]), deg(c[5]), int(c[6]), int(c[7])))
    return out


def track_at(track, t):
    x = [(p[0] - track[0][0]).total_seconds() for p in track]
    at = (t - track[0][0]).total_seconds()
    return float(np.interp(at, x, [p[1] for p in track])), float(np.interp(at, x, [p[2] for p in track]))


def sea_temperature(day, lat, lon):
    url = '%s%s/oisst-avhrr-v02r01.%s.nc' % (OISST, day.strftime('%Y%m'), day.strftime('%Y%m%d'))
    with h5py.File(io.BytesIO(urllib.request.urlopen(url).read()), 'r') as h:
        lats, lons = h['lat'][:], h['lon'][:]
        i, j = np.abs(lats - lat).argmin(), np.abs(lons - lon % 360).argmin()
        a = h['sst'].attrs
        near = h['sst'][0, 0, i - 4:i + 5, j - 4:j + 5].astype(float)     # about a degree each way
        near[near == scalar(a['_FillValue'])] = np.nan                  # land
        if np.isnan(near).all():
            return None
        value = near[4, 4] if not np.isnan(near[4, 4]) else np.nanmean(near)
        return round(float(value * scalar(a['scale_factor']) + scalar(a['add_offset'])), 1)


def key_for(bucket, sat, t):
    prefix = 'ABI-L2-CMIPF/%d/%03d/%02d/' % (t.year, t.timetuple().tm_yday, t.hour)
    xml = urllib.request.urlopen(bucket + '?list-type=2&prefix=' + prefix).read().decode()
    keys = sorted(k for k in re.findall(r'<Key>(.*?)</Key>', xml) if re.search(r'C13_G%s_' % sat[4:], k))
    return keys                               # a scan every 10 minutes, the first one first


def scan_angles(lat, lon, proj):
    """The satellite's viewing angles for a spot on the ground (GOES-R Product User Guide, 5.1.2.8)."""
    req, rpol = proj['semi_major_axis'], proj['semi_minor_axis']
    big_h = proj['perspective_point_height'] + req
    lon0 = np.radians(proj['longitude_of_projection_origin'])
    phi, lam = np.radians(lat), np.radians(lon)
    e2 = 1 - (rpol / req) ** 2
    phic = np.arctan((rpol / req) ** 2 * np.tan(phi))
    rc = rpol / np.sqrt(1 - e2 * np.cos(phic) ** 2)
    sx = big_h - rc * np.cos(phic) * np.cos(lam - lon0)
    sy = -rc * np.cos(phic) * np.sin(lam - lon0)
    sz = rc * np.sin(phic)
    return np.arcsin(-sy / np.sqrt(sx ** 2 + sy ** 2 + sz ** 2)), np.arctan(sz / sx)


def scalar(attr):
    return float(np.asarray(attr).ravel()[0])


def read_grid(url, box):
    """Brightness temperature (kelvin) on the even latitude and longitude grid."""
    west, south, east, north = box
    lons = np.arange(west + STEP / 2, east, STEP)
    lats = np.arange(north - STEP / 2, south, -STEP)
    lon, lat = np.meshgrid(lons, lats)
    with fsspec.open(url, 'rb', block_size=262144, cache_type='blockcache') as f, h5py.File(f, 'r') as h:
        p = h['goes_imager_projection'].attrs
        proj = {k: scalar(p[k]) for k in ('semi_major_axis', 'semi_minor_axis', 'perspective_point_height',
                                          'longitude_of_projection_origin')}
        ax, ay = scan_angles(lat, lon, proj)
        xs, ys = h['x'].attrs, h['y'].attrs
        col = (ax - scalar(xs['add_offset'])) / scalar(xs['scale_factor']) - int(h['x'][0])
        row = (ay - scalar(ys['add_offset'])) / scalar(ys['scale_factor']) - int(h['y'][0])
        c0, r0 = int(col.min()), int(row.min())
        ds = h['CMI']
        raw = ds[r0:int(row.max()) + 2, c0:int(col.max()) + 2].astype(np.int64)
        raw &= 0xFFFF                                             # stored as unsigned
        data = raw * scalar(ds.attrs['scale_factor']) + scalar(ds.attrs['add_offset'])
        data[raw == (int(scalar(ds.attrs['_FillValue'])) & 0xFFFF)] = np.nan
    col, row = col - c0, row - r0
    i, j = np.floor(row).astype(int), np.floor(col).astype(int)
    fi, fj = row - i, col - j
    out = (data[i, j] * (1 - fi) * (1 - fj) + data[i + 1, j] * fi * (1 - fj) +
           data[i, j + 1] * (1 - fi) * fj + data[i + 1, j + 1] * fi * fj)
    if np.isnan(out).mean() > 0.002:
        return None                                               # part of this scan is missing
    return np.where(np.isnan(out), np.nanmax(data), out)


def find_eye(temp, guess, box):
    """[lat, lon] of the middle of the warm spot surrounded by cold cloud, or None."""
    west, north = box[0], box[3]
    h, w = temp.shape
    gy, gx = int((north - guess[0]) / STEP), int((guess[1] - west) / STEP)
    reach = int(0.4 / STEP)
    yy, xx = np.ogrid[:h, :w]
    near = (yy - gy) ** 2 + (xx - gx) ** 2 <= reach ** 2
    ring_far = int(0.6 / STEP)
    angles = np.linspace(0, 2 * np.pi, 32, endpoint=False)
    radii = np.arange(3, ring_far)
    best = None
    # warmest first: the first spot that has cold cloud all around it is the eye
    flat = np.where(near, temp, 0).ravel()
    tried = np.zeros(temp.shape, bool)
    for n in np.argsort(flat)[::-1][:1500]:
        y, x = divmod(int(n), w)
        if tried[y, x]:
            continue
        py = np.clip((y + np.outer(np.sin(angles), radii)).astype(int), 0, h - 1)
        px = np.clip((x + np.outer(np.cos(angles), radii)).astype(int), 0, w - 1)
        ring = temp[py, px].min(axis=1)                       # coldest cloud in each direction
        wall = np.percentile(ring, 90)
        if temp[y, x] - wall < 30 or wall > 220:
            tried[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = True
            continue
        level = (temp[y, x] + wall) / 2
        region, stack = {(y, x)}, [(y, x)]
        while stack and len(region) < 2500:
            a, b = stack.pop()
            for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= c < h and 0 <= d < w and (c, d) not in region and temp[c, d] > level:
                    region.add((c, d))
                    stack.append((c, d))
        ry = np.array([p[0] for p in region])
        rx = np.array([p[1] for p in region])
        if len(region) < 2500 and len(region) >= 9 and max(np.ptp(ry), np.ptp(rx)) * STEP <= 0.8:
            best = [round(float(north - (ry.mean() + 0.5) * STEP), 3), round(float(west + (rx.mean() + 0.5) * STEP), 3)]
            break
        for c, d in region:
            tried[c, d] = True
    return best


def paint(temp):
    stops = [c[0] for c in COLORS]
    rgb = np.dstack([np.interp(temp, stops, [c[1][k] for c in COLORS]) for k in range(3)])
    return Image.fromarray(rgb.astype(np.uint8), 'RGB')


def frame(job):
    n, t, sat, box, track, out = job
    bucket = 'https://noaa-%s.s3.amazonaws.com/' % sat
    for attempt in range(4):
        try:
            temp = None
            for key in key_for(bucket, sat, t):                   # the next scan if one has a gap
                temp = read_grid(bucket + key, box)
                if temp is not None:
                    break
            if temp is None:
                return None
            break
        except Exception as e:                                    # a dropped connection: try again
            print('retry', t, e, file=sys.stderr)
            if attempt == 3:
                return None
    picture = paint(temp)
    picture = picture.resize((round(picture.width * 0.8), round(picture.height * 0.8)), Image.LANCZOS)
    picture.save('%s/%03d.webp' % (out, n), quality=55, method=6)
    stamp = re.search(r'_s\d{9}(\d{2})', key)
    return {'n': n, 't': '%s:%sZ' % (t.strftime('%Y-%m-%dT%H'), stamp.group(1)),
            'eye': find_eye(temp, track_at(track, t), box)}


def build(key, pool):
    storm = STORMS[key]
    out = 'rov2027/storms/' + key
    os.makedirs(out, exist_ok=True)
    track = best_track(storm)
    times = [storm['start'] + dt.timedelta(hours=h) for h in range(HOURS + 1)]
    path = [track_at(track, t) for t in times]
    lat0, lat1 = min(p[0] for p in path), max(p[0] for p in path)
    lon0, lon1 = min(p[1] for p in path), max(p[1] for p in path)
    # the tool's starting view: wide enough for the whole path (the map is 900 by 640)
    center = [round((lon0 + lon1) / 2, 1), round((lat0 + lat1) / 2, 1)]
    wide = round(max(8.5, lon1 - lon0 + 3, (lat1 - lat0 + 3) * 900 / 640), 1)
    tall = wide * 640 / 900
    box = [math.floor(center[0] - wide / 2 - 1), math.floor(center[1] - tall / 2 - 1),
           math.ceil(center[0] + wide / 2 + 1), math.ceil(center[1] + tall / 2 + 1)]
    frames = [f for f in pool.map(frame, [(n, t, storm['sat'], box, track, out) for n, t in enumerate(times)]) if f]
    sheet = []
    for t in times[::6]:
        lat, lon, wind, pres = next(p[1:] for p in track if p[0] == t)
        sheet.append([t.strftime('%b %d %H:%M UTC'), lat, lon, round(wind * 1.852), pres, sea_temperature(t, lat, lon), t.strftime('%Y-%m-%dT%H:00Z')])
    info = {'name': storm['name'], 'satellite': storm['sat'].upper().replace('GOES', 'GOES-'), 'box': box,
            'view': center + [wide], 'frames': frames, 'sheet': sheet}
    with open(out + '/frames.js', 'w') as f:
        f.write('// Made by tools/build_timelapse.py from NOAA pictures and the NHC best track.\n')
        f.write('window.TIMELAPSE_%s = %s;\n' % (key.upper(), json.dumps(info, separators=(',', ':'))))
    print(key, box, wide, len(frames), 'of', len(times), 'frames;', sum(1 for f in frames if f['eye']), 'with an eye', flush=True)


def main():
    with Pool(8) as pool:
        for key in sys.argv[1:] or STORMS:
            build(key, pool)


if __name__ == '__main__':
    main()
