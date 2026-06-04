"""Merge top-500 ranked rows with unified score fields."""
import json

n50 = json.load(open('data/nifty50_ranked_doc_adjusted.json'))
n250 = json.load(open('data/next250_ranked_doc_adjusted.json'))
n200 = json.load(open('data/next200_ranked.json'))


def unify(r):
    r['composite_score'] = r.get('adj_score') or r.get('score_total') or 0
    r['doc_score_delta'] = r.get('doc_delta') or 0
    r['tech_setup_score'] = 0
    return r


for r in n50:
    unify(r)
for r in n250:
    unify(r)
for r in n200:
    unify(r)

seen = set()
uniq = []
for r in n50 + n250 + n200:
    if r['ticker'] in seen:
        continue
    seen.add(r['ticker'])
    uniq.append(r)
uniq.sort(key=lambda r: r['composite_score'], reverse=True)
print(f'merged: {len(uniq)} rows')
json.dump(uniq, open('data/top500_ranked.json', 'w'), indent=2, default=str)
print('wrote data/top500_ranked.json')
print()
print('Top 20 by composite score:')
for i, r in enumerate(uniq[:20], 1):
    fno = 'F&O' if r.get('fno_eligible') else '   '
    name = r['ticker']
    print(f'  {i:2}. {name:14s} {fno}  score={r["composite_score"]:5.1f}  industry={(r.get("industry","?") or "")[:30]}')
