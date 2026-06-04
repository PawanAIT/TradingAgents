"""Show full per-sector candidate pool with MD/F&O flags."""
import json
import sys
import pathlib

sys.path.insert(0, 'tools')
from rank_sectors import fine_sector_for  # noqa: E402

ranked = json.load(open('data/top500_ranked.json'))
buckets = {}
for r in ranked:
    coarse = r.get('sector') or r.get('industry') or 'Diversified'
    fine = fine_sector_for(r['ticker'], coarse)
    buckets.setdefault(fine, []).append(r)

picked = [
    'Power Equipment', 'Exchanges / Depositories', 'Defence',
    'Metals - Mining', 'Metals - Non-Ferrous (Al/Cu/Zn)',
    'Auto - 2W (ICE)', 'Hospitals / Diagnostics',
    'Pharma - Generics (US)',
]

md_files = set()
for p in pathlib.Path('analyses_topmcap').glob('*.md'):
    parts = p.stem.split('_', 1)
    md_files.add(parts[1] if len(parts) == 2 else p.stem)

print('FULL candidate pool for each top-8 sector (sorted by score):')
print('=' * 90)
for sec in picked:
    rows = sorted(buckets.get(sec, []), key=lambda x: -(x.get('composite_score') or 0))
    print(f'\n[{sec}]  total={len(rows)}')
    for i, r in enumerate(rows[:10], 1):
        has_md = 'MD' if r['ticker'] in md_files else '--'
        fno = 'F&O' if r.get('fno_eligible') else '   '
        nm = (r.get('name', '') or '')[:30]
        sc = r.get('composite_score', 0) or 0
        t = r['ticker']
        print(f'  {i:2}. {has_md} {fno}  {t:14s} score={sc:5.1f}  {nm}')
