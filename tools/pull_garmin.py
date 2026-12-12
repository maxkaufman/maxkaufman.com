import json, os, sys, datetime
from garminconnect import Garmin
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data-raw", "garmin")
g = Garmin()
g.login(os.path.expanduser('~/.garminconnect'))
acts = []
start = 0
while True:
    batch = g.get_activities(start, 100)
    if not batch: break
    acts += batch; start += 100
    if len(batch) < 100: break
keep = ['activityId','activityName','startTimeLocal','startTimeGMT','distance','duration','movingDuration',
        'elevationGain','calories','averageHR','maxHR','averageSpeed','maxSpeed','locationName','steps','eventType']
slim = []
for a in acts:
    d = {k: a.get(k) for k in keep}
    d['type'] = (a.get('activityType') or {}).get('typeKey')
    d['eventType'] = (a.get('eventType') or {}).get('typeKey') if isinstance(a.get('eventType'), dict) else a.get('eventType')
    d['manufacturer'] = a.get('manufacturer')
    d['deviceId'] = a.get('deviceId')
    slim.append(d)
json.dump(slim, open(f'{out}/activities.json','w'), indent=0)
extra = {}
for name, fn in [('prs', lambda: g.get_personal_record()), ('race', lambda: g.get_race_predictions()),
                 ('devices', lambda: g.get_devices())]:
    try: extra[name] = fn()
    except Exception as e: extra[name] = {'error': str(e)}
# VO2 max: sample max metrics on the 1st of each month for 3 years
vo2 = {}
today = datetime.date.today()
for m in range(0, 40):
    d = (today.replace(day=1) - datetime.timedelta(days=30*m)).replace(day=15)
    try:
        r = g.get_max_metrics(d.isoformat())
        if r:
            gen = (r[0].get('generic') or {}) if isinstance(r, list) else {}
            if gen.get('vo2MaxPreciseValue'): vo2[d.isoformat()] = gen['vo2MaxPreciseValue']
    except Exception as e: pass
extra['vo2'] = vo2
json.dump(extra, open(f'{out}/extra.json','w'), indent=1, default=str)
print(len(slim), 'activities;', min(a['startTimeLocal'] for a in slim), '->', max(a['startTimeLocal'] for a in slim))
