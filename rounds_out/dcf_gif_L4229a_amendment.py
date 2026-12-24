"""dcf_gif_L4229a_amendment.py - AMENDMENT a to L4229. DEVELOPMENT ONLY, NOT GRADED.
Two measurement faults in the frozen harness, both mine:
 (1) the centre was the brightness centroid, which is NOT the nucleus for a lobed state - it sat at (217.8, 198.2)
     where radial symmetry puts it at (200, 198), an 18-pixel error that corrupts every compact-state profile;
 (2) the l-marker detector fell back to row 0 whenever the ball was mid-slide, producing |m| > l in 45 frames.
Fixed here: a fixed nucleus from radial symmetry, and a marker detector that requires real saturation and otherwise
reports None rather than guessing. The frozen result stands as the graded one."""
import sys, json, math
import numpy as np
from PIL import Image
ROWS = [159, 180, 202, 223, 245, 266]; LABELS = [5, 4, 3, 2, 1, 0]
BANDS = {'n': (452, 482), 'l': (495, 525), 'm': (538, 568)}
CX, CY = 200.0, 198.0
def marker_row(a, band, min_sat=25.0, min_pix=20):
    x0, x1 = band; best = None; bestsat = -1
    for lab, y in zip(LABELS, ROWS):
        patch = a[y - 4:y + 5, x0:x1, :].reshape(-1, 3)
        sel = patch[patch.mean(axis=1) > 80]
        if len(sel) < min_pix: continue
        mean = sel.mean(axis=0)
        sat = float(mean.max() - mean.min())
        if sat > bestsat: bestsat, best = sat, lab
    return (best, round(bestsat, 1)) if bestsat >= min_sat else (None, round(bestsat, 1))
def rings(b, frac=0.40):
    prof = []
    for r in range(3, 190):
        vals = []
        for k in range(0, 360, 2):
            th = k * math.pi / 180
            x = int(round(CX + r * math.cos(th))); y = int(round(CY + r * math.sin(th)))
            if 0 <= x < 430 and 0 <= y < 397: vals.append(b[y, x])
        prof.append(sum(vals) / len(vals) if vals else 0.0)
    p = np.array(prof)
    if p.max() <= 0: return 0, 0
    thr = p.max() * frac
    below = p < thr
    runs = 0
    for i in range(1, len(p)):
        if below[i] and not below[i - 1] and p[:i].max() > thr: runs += 1
    return runs, int(np.argmax(p)) + 3
im = Image.open(sys.argv[1]); out = []; k = 0
while True:
    try: im.seek(k)
    except EOFError: break
    a = np.array(im.convert('RGB')).astype(float)
    nm, ns = marker_row(a, BANDS['n']); lm, ls = marker_row(a, BANDS['l']); mm, ms = marker_row(a, BANDS['m'])
    b = a[:, :430, :].mean(axis=2)
    nr, pk = rings(b)
    out.append({'frame': k, 'n': (nm + 1) if nm is not None else None, 'l': lm, 'm': mm,
                'sats': [ns, ls, ms], 'rings': nr, 'peakR': pk})
    k += 1
clean = [r for r in out if r['n'] and r['l'] is not None and r['m'] is not None
         and r['l'] <= r['n'] - 1 and abs(r['m']) <= r['l']]
for i, r in enumerate(out):
    pv = out[i - 1] if i else None; nx = out[i + 1] if i + 1 < len(out) else None
    key = (r['n'], r['l'], r['m'])
    r['stable'] = bool(pv and nx and (pv['n'], pv['l'], pv['m']) == key and (nx['n'], nx['l'], nx['m']) == key)
st = [r for r in clean if r['stable']]
ok = sum(1 for r in st if r['rings'] == r['n'] - r['l'] - 1)
json.dump({'frames': out, 'clean': len(clean), 'stable_clean': len(st), 'law_ok': ok}, open(sys.argv[2], 'w'), indent=1)
print(f"amendment a: readable frames {len(clean)}/{len(out)}; stable {len(st)}; radial law {ok}/{len(st)}")
seq = []
for r in out:
    key = (r['n'], r['l'], r['m'])
    if key[0] and (not seq or seq[-1][0] != key): seq.append((key, r['frame']))
print('trajectory (state, first frame):')
for key, f in seq: print(f"   f{f:3d}  n={key[0]} l={key[1]} m={key[2]}")
