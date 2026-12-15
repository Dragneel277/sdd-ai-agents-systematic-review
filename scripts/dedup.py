"""De-duplication used in the review (10 Dec 2026).
Usage: python dedup.py
Compares records first by DOI and, when there is no DOI, by title-word overlap
(stop words removed; threshold 0.8 = |A∩B| / min(|A|,|B|)). Prints the new records per source.
Expected output: Scopus 56, WoS 7, IEEE Xplore 1, ACM DL 13 new records (77 in total)."""
import csv, re, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
R = lambda *p: os.path.join(HERE, '..', *p)
STOP = {'a','the','of','in','for','and','with','to','an','on','via','using','from'}
# Documented manual correction: false positive of the title threshold
FORCE_NEW = {'Specification-Guided Synthesis of Deadlock-Free Communication Protocol Refinements with Large Language Models'}
def words(t): return set(re.findall(r'[a-z0-9]+', t.lower())) - STOP
def sim(a, b):
    A, B = words(a), words(b); return len(A & B) / max(1, min(len(A), len(B)))
def load(path, tcol='title', dcol='doi'):
    return [(r[tcol], (r.get(dcol) or '').lower()) for r in csv.DictReader(open(path, encoding='utf-8-sig'))]
pool = load(R('screening', 'screening_openalex_ieee_2026-11-26_original.csv'), 'Title', 'DOI')
total = 0
for name, f in [('Scopus', 'scopus'), ('WoS', 'wos'), ('IEEE Xplore', 'ieee_xplore'), ('ACM DL', 'acm_dl')]:
    recs = load(R('search', 'results', f + '_2026-12-10.csv')); new = 0
    for t, d in recs:
        dup = any(t.lower() == pt.lower() for pt, _ in pool) or (t not in FORCE_NEW) and any(
            (d and pd and d == pd) or sim(t, pt) >= 0.8 for pt, pd in pool)
        if not dup: new += 1; print(f'{name}\tNEW\t{t}')
        pool.append((t, d))
    total += new
    print(f'# {name}: {len(recs)} records, {new} new', file=sys.stderr)
print(f'# total new: {total}', file=sys.stderr)
