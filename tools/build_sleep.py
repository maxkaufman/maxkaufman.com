"""Build sleep-data.js (window.SLEEP) from data-raw/garmin/sleep.json (see pull_sleep.py)."""
import json, os, datetime as dt
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw = json.load(open(os.path.join(root, 'data-raw', 'garmin', 'sleep.json')))
m = lambda s: round((s or 0) / 60)
nights = []
for d in sorted(raw):
    n = raw[d]
    if not n or not n.get('total') or n['total'] < 2 * 3600: continue   # skip naps / watch-off nights
    nights.append([d, n['bed'], n['wake'], m(n['total']), m(n['deep']), m(n['light']), m(n['rem']), m(n['awake']), n.get('score')])
out = {'updated': dt.date.today().isoformat(), 'nights': nights}
with open(os.path.join(root, 'sleep-data.js'), 'w') as f:
    f.write('// Sleep from Garmin: bed/wake times, stages and score per night. No heart rate, breathing or HRV.\n')
    f.write('// [date (morning), bed, wake, total min, deep, light, rem, awake, score]\n')
    f.write('window.SLEEP = ' + json.dumps(out, separators=(',', ':')) + ';\n')
print(len(nights), 'nights', nights[0][0] if nights else '', '->', nights[-1][0] if nights else '')
