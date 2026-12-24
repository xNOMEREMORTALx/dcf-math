"""dcf_gif_L4229.py - DCF L4229 harness: read the (n, l, m) trajectory of Ben Bartlett's hydrogen animation from its
own on-screen indicator, and test the frames against the hydrogen node laws.
Gary NOMEREMORTAL Mason. MIT. The GIF is Ben Bartlett's work and is read here, not reproduced."""
import sys, json, math
import numpy as np
from PIL import Image
ROWS = [159, 180, 202, 223, 245, 266]          # marker rows, labelled 5,4,3,2,1,0 top to bottom
LABELS = [5, 4, 3, 2, 1, 0]
BANDS = {'n': (452, 482), 'l': (495, 525), 'm': (538, 568)}
def marker_row(a, band):
    """the row whose patch is most colour-saturated: the coloured ball, not the grey dashes."""
    x0, x1 = band; best = None; bestsat = -1
    for lab, y in zip(LABELS, ROWS):
        patch = a[y - 3:y + 4, x0:x1, :].reshape(-1, 3)
        sel = patch[patch.mean(axis=1) > 90]
        if len(sel) < 8: continue
        mean = sel.mean(axis=0)
        sat = float(mean.max() - mean.min())
        if sat > bestsat: bestsat, best = sat, lab
    return best, bestsat
def centre_of(b):
    ys, xs = np.mgrid[0:b.shape[0], 0:b.shape[1]]
    w = b.copy()
    return float((w * xs).sum() / w.sum()), float((w * ys).sum() / w.sum())
def radial_profile(b, cx, cy, R, angles):
    prof = []
    for r in range(2, R):
        vals = []
        for th in angles:
            x = int(round(cx + r * math.cos(th))); y = int(round(cy + r * math.sin(th)))
            if 0 <= x < b.shape[1] and 0 <= y < b.shape[0]: vals.append(b[y, x])
        prof.append(sum(vals) / len(vals) if vals else 0.0)
    return np.array(prof)
def count_minima(prof, frac=0.45, sep=4):
    if prof.max() <= 0: return 0
    thr = prof.max() * frac
    mins = [i for i in range(2, len(prof) - 2)
            if prof[i] < prof[i - 2] and prof[i] < prof[i + 2] and prof[i] < thr]
    grp = []
    for i in mins:
        if grp and i - grp[-1][-1] <= sep: grp[-1].append(i)
        else: grp.append([i])
    return len(grp)
def angular_minima(b, cx, cy, r, n=720, frac=0.45):
    vals = []
    for k in range(n):
        th = 2 * math.pi * k / n
        x = int(round(cx + r * math.cos(th))); y = int(round(cy + r * math.sin(th)))
        vals.append(b[y, x] if 0 <= x < b.shape[1] and 0 <= y < b.shape[0] else 0.0)
    v = np.array(vals)
    if v.max() <= 0: return 0
    thr = v.max() * frac
    below = v < thr
    # count circular runs of "below"
    runs = 0
    for i in range(n):
        if below[i] and not below[i - 1]: runs += 1
    return runs
def analyse(path):
    im = Image.open(path)
    out = []
    k = 0
    while True:
        try: im.seek(k)
        except EOFError: break
        a = np.array(im.convert('RGB')).astype(float)
        marks = {}
        for key, band in BANDS.items():
            lab, sat = marker_row(a, band)
            marks[key] = lab; marks[key + '_sat'] = round(sat, 1)
        b = a[:, :430, :].mean(axis=2)
        cx, cy = centre_of(b)
        R = int(min(cx, cy, b.shape[1] - cx, b.shape[0] - cy)) - 2
        # radial profile over all angles, and along a few fixed rays
        prof_all = radial_profile(b, cx, cy, R, [2 * math.pi * j / 360 for j in range(360)])
        rad_all = count_minima(prof_all)
        rpk = int(np.argmax(prof_all)) + 2 if len(prof_all) else 0
        ang = angular_minima(b, cx, cy, max(8, rpk))
        out.append({'frame': k, 'n_mark': marks['n'], 'l_mark': marks['l'], 'm_mark': marks['m'],
                    'n_sat': marks['n_sat'], 'l_sat': marks['l_sat'], 'm_sat': marks['m_sat'],
                    'cx': round(cx, 1), 'cy': round(cy, 1),
                    'radial_minima': rad_all, 'angular_minima': ang, 'peak_radius': rpk})
        k += 1
    return out
if __name__ == '__main__':
    rows = analyse(sys.argv[1])
    # derived quantum numbers: n = marker + 1 (n starts at 1), l and m read directly
    for r in rows:
        r['n'] = (r['n_mark'] + 1) if r['n_mark'] is not None else None
        r['l'] = r['l_mark']; r['m'] = r['m_mark']
        r['valid'] = (r['n'] is not None and r['l'] is not None and r['m'] is not None
                      and r['l'] <= r['n'] - 1 and abs(r['m']) <= r['l'])
    # stable frames: same (n,l,m) as both neighbours
    for i, r in enumerate(rows):
        prev = rows[i - 1] if i > 0 else None; nxt = rows[i + 1] if i + 1 < len(rows) else None
        key = (r['n'], r['l'], r['m'])
        r['stable'] = bool(prev and nxt and (prev['n'], prev['l'], prev['m']) == key
                           and (nxt['n'], nxt['l'], nxt['m']) == key)
        r['radial_pred'] = (r['n'] - r['l'] - 1) if r['valid'] else None
        r['angular_pred'] = (2 * (r['l'] - abs(r['m']))) if r['valid'] else None
    states = sorted({(r['n'], r['l'], r['m']) for r in rows if r['valid']})
    json.dump({'frames': rows, 'distinct_states': [list(s) for s in states],
               'max_n': max((r['n'] for r in rows if r['valid']), default=None),
               'n_frames': len(rows)}, open(sys.argv[2], 'w'), indent=1)
    print('frames', len(rows), 'distinct states', len(states), 'max n', max((r['n'] for r in rows if r['valid']), default=None))
    print('all markers valid (l<=n-1, |m|<=l):', all(r['valid'] for r in rows))
    st = [r for r in rows if r['stable'] and r['valid']]
    print('stable frames', len(st), 'radial law holds on them:',
          sum(1 for r in st if r['radial_minima'] == r['radial_pred']), '/', len(st))
