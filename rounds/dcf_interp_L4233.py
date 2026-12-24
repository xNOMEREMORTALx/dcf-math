"""dcf_interp_L4233.py - DCF L4233 harness: is the animation's interpolation eased or linear, are the three balls
synchronised, and do the transitions respect electric-dipole selection rules?
Gary NOMEREMORTAL Mason. MIT. Input is the continuous ball-position series measured in L4229 amendment a."""
import sys, json, math
def models(t):
    """the three candidate shapes on t in [0,1]."""
    return {'linear': t,
            'smoothstep': 3 * t * t - 2 * t ** 3,
            'cosine': (1 - math.cos(math.pi * t)) / 2}
def fit_rms(vals):
    """vals: the ball positions across one transition, endpoints included. Normalise to [0,1] and score each model."""
    a, b = vals[0], vals[-1]
    if abs(b - a) < 0.5 or len(vals) < 4: return None
    y = [(v - a) / (b - a) for v in vals]
    n = len(vals) - 1
    out = {}
    for name in ('linear', 'smoothstep', 'cosine'):
        s = 0.0
        for i, yi in enumerate(y):
            s += (yi - models(i / n)[name]) ** 2
        out[name] = (s / len(y)) ** 0.5
    return out
def runs(rows):
    """segment into settled runs and transitions using the integer test."""
    seq = []
    for r in rows:
        if all(r[c] is not None and abs(r[c] - round(r[c])) < 0.15 for c in 'nlm'):
            st = (int(round(r['n'])) + 1, int(round(r['l'])), abs(int(round(r['m']))))
        else:
            st = None
        if not seq or seq[-1][0] != st: seq.append([st, r['f'], r['f']])
        else: seq[-1][2] = r['f']
    return seq
if __name__ == '__main__':
    rows = json.load(open(sys.argv[1]))
    by_f = {r['f']: r for r in rows}
    seq = runs(rows)
    settled = [s for s in seq if s[0]]
    # transitions: a gap between two settled runs
    trans = []
    for i in range(len(seq) - 1):
        if seq[i][0] is None and i > 0 and seq[i + 1][0] and seq[i - 1][0]:
            f0, f1 = seq[i - 1][2], seq[i + 1][1]
            trans.append({'from': seq[i - 1][0], 'to': seq[i + 1][0], 'f0': f0, 'f1': f1,
                          'duration': f1 - f0})
    # F1: fit each changing component over each transition
    fits = []
    for t in trans:
        for ci, c in enumerate('nlm'):
            vals = [by_f[f][c] for f in range(t['f0'], t['f1'] + 1) if by_f.get(f, {}).get(c) is not None]
            if len(vals) < 4: continue
            r = fit_rms(vals)
            if r is None: continue
            best = min(r, key=r.get)
            fits.append({'from': t['from'], 'to': t['to'], 'component': c, 'npts': len(vals),
                         'rms': {k: round(v, 4) for k, v in r.items()}, 'best': best})
    # F2: synchronisation - for transitions where >1 component changes, do they start and end together?
    sync = []
    for t in trans:
        moving = []
        for c in 'nlm':
            vals = [(f, by_f[f][c]) for f in range(t['f0'], t['f1'] + 1) if by_f.get(f, {}).get(c) is not None]
            if len(vals) < 3: continue
            a, b = vals[0][1], vals[-1][1]
            if abs(b - a) < 0.5: continue
            # first and last frame where the value has moved more than 10% / less than 90%
            lo = min(a, b) + 0.1 * abs(b - a); hi = min(a, b) + 0.9 * abs(b - a)
            mid = [f for f, v in vals if lo <= v <= hi]
            if mid: moving.append({'c': c, 'start': mid[0], 'end': mid[-1]})
        if len(moving) >= 2:
            starts = [m['start'] for m in moving]; ends = [m['end'] for m in moving]
            sync.append({'from': t['from'], 'to': t['to'], 'moving': moving,
                         'start_spread': max(starts) - min(starts), 'end_spread': max(ends) - min(ends)})
    # F3: durations
    durs = [t['duration'] for t in trans]
    # F4 (development, recorded not graded): selection rules on the settled sequence
    states = [s[0] for s in settled]
    compact = []
    for s in states:
        if not compact or compact[-1] != s: compact.append(s)
    viol = []
    for i in range(len(compact) - 1):
        (n1, l1, m1), (n2, l2, m2) = compact[i], compact[i + 1]
        dl = l2 - l1; dm = abs(m2) - abs(m1)
        if abs(dl) != 1: viol.append({'from': compact[i], 'to': compact[i + 1], 'dl': dl, 'dm': dm})
    out = {'n_transitions': len(trans), 'durations': durs,
           'duration_mean': round(sum(durs) / len(durs), 2) if durs else None,
           'duration_min': min(durs) if durs else None, 'duration_max': max(durs) if durs else None,
           'fits': fits,
           'best_counts': {k: sum(1 for f in fits if f['best'] == k) for k in ('linear', 'smoothstep', 'cosine')},
           'linear_beaten': sum(1 for f in fits if f['rms']['linear'] > min(f['rms']['smoothstep'], f['rms']['cosine'])),
           'sync': sync,
           'sync_ok': sum(1 for s in sync if s['start_spread'] <= 2 and s['end_spread'] <= 2),
           'compact_sequence': compact, 'selection_violations': viol,
           'n_steps': len(compact) - 1}
    json.dump(out, open(sys.argv[2], 'w'), indent=1)
    print('transitions', len(trans), 'fits', len(fits), 'best:', out['best_counts'])
    print('linear beaten in', out['linear_beaten'], 'of', len(fits))
    print('durations', out['duration_min'], '-', out['duration_max'], 'mean', out['duration_mean'])
    print('multi-component transitions', len(sync), 'synchronised', out['sync_ok'])
    print('selection-rule violations', len(viol), 'of', out['n_steps'], 'steps')
