"""Pull nightly sleep from Garmin into data-raw/garmin/sleep.json.

Keeps only: bed/wake time, total, deep/light/REM/awake seconds and the sleep score.
No heart rate, HRV, breathing or stress. Resumable: nights already saved are skipped.
Run with: uvx --python 3.12 --with garminconnect python tools/pull_sleep.py
"""
import json, os, time, datetime as dt
from garminconnect import Garmin
raw = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data-raw', 'garmin')
out = f'{raw}/sleep.json'
g = Garmin(); g.login(os.path.expanduser('~/.garminconnect'))
acts = json.load(open(f'{raw}/activities.json'))
first = min(a['startTimeLocal'][:10] for a in acts if a.get('source', 'G') != 'S') if acts else '2025-01-01'
first = min(first, '2025-02-01')
nights = json.load(open(out)) if os.path.exists(out) else {}
d, end = dt.date.fromisoformat(first) - dt.timedelta(days=30), dt.date.today()
while d <= end:
    k = d.isoformat()
    if k not in nights:
        try:
            s = (g.get_sleep_data(k) or {}).get('dailySleepDTO') or {}
            if s.get('sleepStartTimestampLocal') and s.get('sleepEndTimestampLocal'):
                f = lambda ms: dt.datetime.utcfromtimestamp(ms / 1000).strftime('%H:%M')
                nights[k] = {'bed': f(s['sleepStartTimestampLocal']), 'wake': f(s['sleepEndTimestampLocal']),
                             'total': s.get('sleepTimeSeconds'), 'deep': s.get('deepSleepSeconds'), 'light': s.get('lightSleepSeconds'),
                             'rem': s.get('remSleepSeconds'), 'awake': s.get('awakeSleepSeconds'),
                             'score': ((s.get('sleepScores') or {}).get('overall') or {}).get('value')}
            else:
                nights[k] = None
        except Exception as e:
            print('skip', k, e)
        time.sleep(0.2)
        if len(nights) % 50 == 0: json.dump(nights, open(out, 'w'))
    d += dt.timedelta(days=1)
json.dump(nights, open(out, 'w'))
ok = {k: v for k, v in nights.items() if v}
print(len(nights), 'days checked;', len(ok), 'nights;', min(ok), '->', max(ok))
