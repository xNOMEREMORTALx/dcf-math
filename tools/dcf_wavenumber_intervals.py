"""dcf_wavenumber_intervals.py - lead L4381-W (development, not graded). Gary NOMEREMORTAL Mason. MIT.
For each primitive 7-smooth hydrogen pair (n1, n2) (list proved complete, see notes), print the exact wavenumber
factor (n2^2 - n1^2)/(n1 n2)^2, its octave-reduced ratio in [1, 2), cents, and its (3, 5, 7) lattice coordinates.
Usage: python3 -I dcf_wavenumber_intervals.py"""
from fractions import Fraction
from math import log2

PAIRS = [(1,2),(1,3),(2,3),(1,4),(3,4),(1,5),(2,5),(3,5),(4,5),(1,6),(1,7),(2,7),(3,7),(5,7),(1,8),(7,8),
         (1,9),(5,9),(7,9),(1,15),(9,16),(7,25),(24,25),(1,49)]
NAMES = {Fraction(1): 'unison', Fraction(3,2): 'perfect fifth', Fraction(4,3): 'perfect fourth', Fraction(5,4): 'major third',
         Fraction(6,5): 'minor third', Fraction(5,3): 'major sixth', Fraction(8,5): 'minor sixth', Fraction(9,8): 'major tone',
         Fraction(10,9): 'minor tone', Fraction(16,15): 'diatonic semitone', Fraction(15,8): 'major seventh',
         Fraction(16,9): 'minor seventh (Pyth.)', Fraction(9,5): 'minor seventh (just)', Fraction(7,4): 'harmonic seventh',
         Fraction(7,6): 'septimal minor third', Fraction(8,7): 'septimal whole tone', Fraction(7,5): 'septimal tritone',
         Fraction(10,7): 'Euler tritone', Fraction(21,16): 'septimal fourth', Fraction(36,35): 'septimal diesis',
         Fraction(25,24): 'chromatic semitone', Fraction(27,16): 'Pythagorean major sixth', Fraction(32,27): 'Pythagorean minor third',
         Fraction(45,32): 'augmented fourth', Fraction(64,45): 'diminished fifth', Fraction(50,49): 'jubilisma',
         Fraction(49,48): 'slendro diesis', Fraction(64,63): 'septimal comma', Fraction(15,14): 'septimal diatonic semitone',
         Fraction(28,27): 'septimal third-tone', Fraction(25,16): 'augmented fifth', Fraction(125,64): 'augmented seventh',
         Fraction(35,32): 'septimal neutral second', Fraction(63,32): 'octave-reduced 63/32', Fraction(49,32): 'septimal 49/32',
         Fraction(12,7): 'septimal major sixth', Fraction(81,80): 'syntonic comma', Fraction(225,224): 'septimal kleisma',
         Fraction(2401,2400): 'breedsma', Fraction(256,243): 'Pythagorean limma', Fraction(14,9): 'septimal minor sixth', Fraction(9,7): 'septimal major third'}

def octave(q):
    while q >= 2: q /= 2
    while q < 1: q *= 2
    return q

def coords(q):
    out = []
    for p in (3, 5, 7):
        e = 0; n, d = q.numerator, q.denominator
        while n % p == 0: n //= p; e += 1
        while d % p == 0: d //= p; e -= 1
        out.append(e)
    return tuple(out)

def rows():
    for a, b in PAIRS:
        w = Fraction(b * b - a * a, (a * b) ** 2)
        o = octave(w); r = octave(1 / w)
        yield a, b, w, o, 1200 * log2(float(o)), coords(w), NAMES.get(o, ''), r, NAMES.get(r, '')

if __name__ == '__main__':
    print('| n1 -> n2 | wavenumber factor w | w octave-reduced | cents | (3,5,7) of w | name | 1/w octave-reduced | name |')
    print('|---|---|---|---|---|---|---|---|')
    for a, b, w, o, c, xyz, nm, r, nr in rows():
        print('| %d -> %d | %s | %s | %.1f | %s | %s | %s | %s |' % (a, b, w, o, c, xyz, nm, r, nr))
