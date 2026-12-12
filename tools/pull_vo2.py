"""Pull running VO2 max history from Garmin into data-raw/garmin/extra.json (key 'vo2').

Garmin only recomputes VO2 max after a run, so this checks each day that had a run.
Run with: uvx --python 3.12 --with garminconnect python tools/pull_vo2.py
"""
import json, os, time
from garminconnect import Garmin
raw = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data-raw', 'garmin')
g = Garmin(); g.login(os.path.expanduser('~/.garminconnect'))
acts = json.load(open(f'{raw}/activities.json'))
days = sorted({a['startTimeLocal'][:10] for a in acts if 'running' in (a.get('type') or '')})
vo2 = {}
for d in days:
    try:
        r = g.get_max_metrics(d)
        gen = (r[0].get('generic') or {}) if isinstance(r, list) and r else {}
        v = gen.get('vo2MaxPreciseValue') or gen.get('vo2MaxValue')
        if v: vo2[d] = round(float(v), 1)
    except Exception as e:
        print('skip', d, e)
    time.sleep(0.25)
extra = json.load(open(f'{raw}/extra.json'))
extra['vo2'] = vo2
json.dump(extra, open(f'{raw}/extra.json', 'w'), indent=1, default=str)
print(len(days), 'run days checked;', len(vo2), 'VO2 readings;', min(vo2) if vo2 else '-', '->', max(vo2) if vo2 else '-')
