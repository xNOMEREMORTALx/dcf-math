"""dcf_grade_L4197.py - grader for L4197. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
H = d['homology']; S = d['square_only']
q1 = all(r['row_all_cycles'] and r['col_all_cycles'] and r['diag_all_cycles'] and
         r['row_all_nontrivial'] and r['col_all_nontrivial'] and r['diag_all_nontrivial'] and
         r['H1_dim'] == 2 for r in H)
q2 = all(r['row_all_homologous'] and r['col_all_homologous'] for r in H)
q3 = all(r['diag_equals_row_plus_col'] for r in H)
q4 = all((not r['antidiag_is_a_lattice_loop']) and r.get('sq_diag_constant') is True
         and r.get('sq_antidiag_constant') is False for r in H if r['m'] % 2 == 1)
q5 = all(e['sq_row_constant'] and e['sq_col_constant'] and e['sq_diag_constant']
         and not e['sq_antidiag_constant'] and e['sq_antidiag_distinct'] == e['m'] for e in S)
q6 = all(e['sq_diag_constant'] for e in S if e['div_by_3'])
res = [('Q1', q1, f"{sum(1 for r in H if r['H1_dim']==2)}/{len(H)} complexes: all loops cycles, non-trivial, dim H1 = 2"),
       ('Q2', q2, f"{sum(1 for r in H if r['row_all_homologous'] and r['col_all_homologous'])}/{len(H)} have all rows and all columns homologous"),
       ('Q3', q3, f"{sum(1 for r in H if r['diag_equals_row_plus_col'])}/{len(H)} have diag = row + col in H1"),
       ('Q4', q4, "GF(2) homology cannot distinguish (1,1) from (1,-1), yet the square does: " +
                  f"{sum(1 for r in H if r['m']%2==1 and not r['antidiag_is_a_lattice_loop'] and r.get('sq_diag_constant') and r.get('sq_antidiag_constant') is False)}/"
                  f"{sum(1 for r in H if r['m']%2==1)} confirm both halves"),
       ('Q5', q5, f"{sum(1 for e in S if e['sq_row_constant'] and e['sq_col_constant'] and e['sq_diag_constant'] and not e['sq_antidiag_constant'] and e['sq_antidiag_distinct']==e['m'])}/{len(S)} blind orders: constant on the three lattice directions, m distinct values on (1,-1)"),
       ('Q6', q6, f"{sum(1 for e in S if e['div_by_3'] and e['sq_diag_constant'])}/{sum(1 for e in S if e['div_by_3'])} orders divisible by 3 keep (1,1) constancy")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
