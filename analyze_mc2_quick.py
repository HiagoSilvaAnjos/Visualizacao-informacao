import json
from collections import Counter
import datetime

with open(r'VAST_Challenge_2026_MC2\VAST_Challenge_2026_MC2\MC2 data.json', 'r', encoding='utf-8') as f:
    mc2 = json.load(f)

events = mc2['events']
short_names = [e.get('short_name') for e in events]
sn_counts = Counter(short_names)
print('short_name frequencies:')
for sn, cnt in sn_counts.most_common():
    print(f'  {sn}: {cnt}')

print()
for sn in list(sn_counts.keys())[:8]:
    sample = next((e for e in events if e['short_name'] == sn), None)
    if sample:
        dkeys = list(sample['details'].keys())[:6]
        print(f'  [{sn}] details keys: {dkeys}')

whens = [e['when'] for e in events if e.get('when')]
print()
print('Min timestamp:', min(whens), '->', datetime.datetime.fromtimestamp(min(whens)))
print('Max timestamp:', max(whens), '->', datetime.datetime.fromtimestamp(max(whens)))
print('Null when:', sum(1 for e in events if not e.get('when')))

# parties analysis
all_parties = []
for e in events:
    all_parties.extend(e.get('parties', []))
party_counts = Counter(all_parties)
print()
print('Total unique parties:', len(party_counts))
print('Top 15 parties:')
for p, c in party_counts.most_common(15):
    print(f'  {p}: {c}')

# party types
party_types = Counter(p.split(':')[0] for p in all_parties)
print()
print('Party types:', dict(party_types))
