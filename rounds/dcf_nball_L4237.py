"""dcf_nball_L4237.py - DCF L4237 harness: is the n ball's easing physical (leads E42, E43)?
Gary NOMEREMORTAL Mason. MIT. Input: the continuous ball-position series from L4229 amendment a.
Candidate parameterisations for n(t) during a transition n1 -> n2:
  linear      n = n1 + t(n2-n1)
  smoothstep  eased, 3t^2-2t^3                      [animation]
  cosine      eased, (1-cos pi t)/2                 [animation; also the Rabi population]
  radial      LINEAR IN <r> ~ n^2:  n = sqrt(n1^2 + t(n2^2 - n1^2))      [physical]
  energy      LINEAR IN E ~ -1/n^2: n = 1/sqrt(1/n1^2 + t(1/n2^2 - 1/n1^2))  [physical]"""
import sys, json, math
MODELS = ('linear', 'smoothstep', 'cosine', 'radial', 'energy')
def predict(model, t, a, b):
    if model == 'linear': s = t
    elif model == 'smoothstep': s = 3 * t * t - 2 * t ** 3
    elif model == 'cosine': s = (1 - math.cos(math.pi * t)) / 2
    elif model == 'radial':
        return math.sqrt(a * a + t * (b * b - a * a))
    elif model == 'energy':
        inv = 1.0 / (a * a) + t * (1.0 / (b * b) - 1.0 / (a * a))
        return 1.0 / math.sqrt(inv) if inv > 0 else float('nan')
    return a + s * (b - a)
def fit(vals, a, b):
    n = len(vals) - 1
    out = {}
    for m in MODELS:
        s = 0.0; ok = True
        for i, v in enumerate(vals):
            p = predict(m, i / n, a, b)
            if p != p: ok = False; break
            s += (v - p) ** 2
        out[m] = round((s / len(vals)) ** 0.5, 4) if ok else None
    return out
def runs(rows):
    seq = []
    for r in rows:
        if all(r[c] is not None and abs(r[c] - round(r[c])) < 0.15 for c in 'nlm'):
            st = (int(round(r['n'])) + 1, int(round(r['l'])), abs(int(round(r['m']))))
        else: st = None
        if not seq or seq[-1][0] != st: seq.append([st, r['f'], r['f']])
        else: seq[-1][2] = r['f']
    return seq
if __name__ == '__main__':
    rows = json.load(open(sys.argv[1])); by_f = {r['f']: r for r in rows}
    seq = runs(rows)
    trans = []
    for i in range(1, len(seq) - 1):
        if seq[i][0] is None and seq[i - 1][0] and seq[i + 1][0]:
            trans.append({'from': seq[i - 1][0], 'to': seq[i + 1][0],
                          'f0': seq[i - 1][2], 'f1': seq[i + 1][1]})
    nfits = []
    for t in trans:
        n1, n2 = t['from'][0], t['to'][0]
        if n1 == n2: continue
        vals = [by_f[f]['n'] + 1 for f in range(t['f0'], t['f1'] + 1) if by_f.get(f, {}).get('n') is not None]
        if len(vals) < 5: continue
        r = fit(vals, vals[0], vals[-1])
        avail = {k: v for k, v in r.items() if v is not None}
        best = min(avail, key=avail.get)
        phys = {k: v for k, v in avail.items() if k in ('radial', 'energy')}
        anim = {k: v for k, v in avail.items() if k in ('smoothstep', 'cosine')}
        nfits.append({'from': t['from'], 'to': t['to'], 'npts': len(vals), 'rms': r, 'best': best,
                      'best_physical': min(phys, key=phys.get) if phys else None,
                      'best_animation': min(anim, key=anim.get) if anim else None,
                      'phys_gap': round(abs(phys.get('radial', 0) - phys.get('energy', 0)), 4) if len(phys) == 2 else None})
    # E43: does duration scale with the quantum-number distance travelled?
    pairs = []
    for t in trans:
        d = sum(abs(x - y) for x, y in zip(t['from'], t['to']))
        pairs.append({'dist': d, 'duration': t['f1'] - t['f0'], 'from': t['from'], 'to': t['to']})
    if len(pairs) > 2:
        xs = [p['dist'] for p in pairs]; ys = [p['duration'] for p in pairs]
        mx = sum(xs) / len(xs); my = sum(ys) / len(ys)
        num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        den = (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** 0.5
        corr = round(num / den, 4) if den else None
    else: corr = None
    counts = {}
    for f in nfits: counts[f['best']] = counts.get(f['best'], 0) + 1
    mean_res = round(sum(min(v for v in f['rms'].values() if v is not None) for f in nfits) / len(nfits), 4) if nfits else None
    out = {'n_transitions_with_dn': len(nfits), 'fits': nfits, 'best_counts': counts,
           'animation_wins': sum(1 for f in nfits if f['best'] in ('smoothstep', 'cosine')),
           'physical_wins': sum(1 for f in nfits if f['best'] in ('radial', 'energy')),
           'linear_wins': sum(1 for f in nfits if f['best'] == 'linear'),
           'mean_best_residual': mean_res,
           'phys_gaps': [f['phys_gap'] for f in nfits if f['phys_gap'] is not None],
           'E43_pairs': pairs, 'E43_corr': corr}
    json.dump(out, open(sys.argv[2], 'w'), indent=1)
    print('n-changing transitions:', len(nfits), 'best model counts:', counts)
    print('animation wins', out['animation_wins'], 'physical wins', out['physical_wins'], 'linear', out['linear_wins'])
    print('mean best residual', mean_res, ' physical-model gaps', out['phys_gaps'])
    print('E43 duration vs distance correlation:', corr)
