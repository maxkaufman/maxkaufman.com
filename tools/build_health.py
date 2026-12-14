"""Build health-data.js for the site from raw Garmin (and optionally Strava) exports.

Usage:
  python3 tools/build_health.py [--strava path/to/strava_export_folder]

Reads data-raw/garmin/activities.json + extra.json (made by tools/pull_garmin.py).
Only workout-level facts are published: date, sport, distance, duration and source.
No heart rate, GPS, locations, activity names or times of day.
"""
import csv, json, sys, datetime, os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'data-raw')
MI = 1609.344

SPORT = {
    'running': 'Run', 'treadmill_running': 'Run', 'track_running': 'Run', 'trail_running': 'Run', 'Run': 'Run',
    'Virtual Run': 'Run', 'Trail Run': 'Run',
    'strength_training': 'Strength', 'Weight Training': 'Strength', 'Workout': 'Strength', 'Crossfit': 'Strength',
    'cycling': 'Ride', 'indoor_cycling': 'Ride', 'road_biking': 'Ride', 'mountain_biking': 'Ride', 'Ride': 'Ride',
    'Virtual Ride': 'Ride', 'Mountain Bike Ride': 'Ride', 'E-Bike Ride': 'Ride',
    'lap_swimming': 'Swim', 'open_water_swimming': 'Swim', 'Swim': 'Swim',
    'walking': 'Walk', 'hiking': 'Walk', 'Walk': 'Walk', 'Hike': 'Walk',
    'soccer': 'Soccer', 'Soccer': 'Soccer', 'Football (Soccer)': 'Soccer', 'Rowing': 'Other',
    'yoga': 'Yoga', 'Yoga': 'Yoga',
}

def garmin():
    acts = json.load(open(os.path.join(RAW, 'garmin', 'activities.json')))
    out = []
    for a in acts:
        out.append({
            'start': a['startTimeLocal'],
            'sport': SPORT.get(a['type'], 'Other'),
            'm': a.get('distance') or 0,
            's': a.get('duration') or 0,
            'src': 'G',
        })
    return out

def strava(folder):
    """Strava's account export: activities.csv in the zip's top folder."""
    rows = list(csv.reader(open(os.path.join(folder, 'activities.csv'), encoding='utf-8')))
    head = rows[0]
    def col(name, nth=0):
        idx = [i for i, h in enumerate(head) if h == name]
        return idx[nth] if len(idx) > nth else None
    i_date, i_type, i_el = col('Activity Date'), col('Activity Type'), col('Elapsed Time')
    i_dist_m = col('Distance', 1)  # second "Distance" column is metres
    out = []
    for r in rows[1:]:
        try:
            d = datetime.datetime.strptime(r[i_date], '%b %d, %Y, %I:%M:%S %p')  # UTC
        except ValueError:
            continue
        m = float(r[i_dist_m] or 0) if i_dist_m is not None else 0
        out.append({'start': d.strftime('%Y-%m-%d %H:%M:%S'), 'utc': True, 'sport': SPORT.get(r[i_type], 'Other'),
                    'm': m, 's': float(r[i_el] or 0), 'src': 'S'})
    return out

def merge(g, s):
    """Keep every Garmin activity; add Strava ones that don't match a Garmin one
    (same sport, start within 14h to absorb UTC vs local, distance within 3%, or time within 40% if no distance)."""
    gi = [(datetime.datetime.fromisoformat(a['start']), a) for a in g]
    kept = []
    for a in s:
        t = datetime.datetime.fromisoformat(a['start'])
        # Strava's time is elapsed (pauses included), so match on distance when both have one
        def same(b):
            if b['m'] > 100 and a['m'] > 100:
                return abs(b['m'] - a['m']) <= 0.03 * max(b['m'], a['m'])
            return abs(b['s'] - a['s']) <= 0.4 * max(b['s'], a['s'], 1)
        dup = any(b['sport'] == a['sport'] and abs((bt - t).total_seconds()) < 14 * 3600 and same(b) for bt, b in gi)
        if not dup:
            kept.append(a)
    return g + kept, len(s) - len(kept)

def main():
    acts = garmin()
    dupes = 0
    if '--strava' in sys.argv:
        s = strava(sys.argv[sys.argv.index('--strava') + 1])
        acts, dupes = merge(acts, s)
    acts.sort(key=lambda a: a['start'])
    extra = json.load(open(os.path.join(RAW, 'garmin', 'extra.json')))

    rows = [[a['start'][:10], a['sport'], round(a['m'] / MI, 2), round(a['s'] / 60, 1), a['src']] for a in acts]

    prs = {}
    names = {3: '5K', 4: '10K', 5: 'Half marathon', 6: 'Marathon', 7: 'Longest run', 8: 'Longest ride'}
    for p in extra.get('prs') or []:
        n = names.get(p['typeId'])
        if not n: continue
        kind = 'dist' if p['typeId'] in (7, 8) else 'time'
        val = round(p['value'] / MI, 1) if kind == 'dist' else round(p['value'])
        prs[n] = {'v': val, 'kind': kind, 'date': p['actStartDateTimeInGMTFormatted'][:10]}
    # Strava-only runs could beat Garmin's longest run/ride
    for n, sp in (('Longest run', 'Run'), ('Longest ride', 'Ride')):
        best = max((r for r in rows if r[1] == sp), key=lambda r: r[2], default=None)
        if best and (n not in prs or best[2] > prs[n]['v']):
            prs[n] = {'v': best[2], 'kind': 'dist', 'date': best[0]}

    # Races before the Garmin: a whole Strava run of the distance (elapsed time, so never flattering)
    for n, lo, hi in (('Half marathon', 13.1, 13.6), ('Marathon', 26.2, 27.0)):
        best = min((r for r in rows if r[1] == 'Run' and lo <= r[2] <= hi), key=lambda r: r[3], default=None)
        if best and (n not in prs or best[3] * 60 < prs[n]['v']):
            prs[n] = {'v': round(best[3] * 60), 'kind': 'time', 'date': best[0]}
    # Official race results, which the watch data can't give exactly (courses measure long)
    RACES = {'1 mile': ('2024-06-10', 5 * 60 + 48), 'Half marathon': ('2024-10-20', 1 * 3600 + 48 * 60 + 50)}
    for n, (d, secs) in RACES.items():
        if n not in prs or secs < prs[n]['v']:
            prs[n] = {'v': secs, 'kind': 'time', 'date': d}
    order = ['1 mile', '5K', '10K', 'Half marathon', 'Marathon', 'Longest run', 'Longest ride']
    prs = {k: prs[k] for k in order if k in prs}

    r = extra.get('race') or {}
    race = {k: r.get(f) for k, f in (('5K', 'time5K'), ('10K', 'time10K'), ('Half', 'timeHalfMarathon'), ('Marathon', 'timeMarathon')) if r.get(f)}
    vo2 = sorted([d, v] for d, v in (extra.get('vo2') or {}).items())
    dev = (extra.get('devices') or [{}])[0].get('productDisplayName') if isinstance(extra.get('devices'), list) else None

    src = Counter(a['src'] for a in acts)
    data = {
        'updated': datetime.date.today().isoformat(),
        'device': dev,
        'sources': {'garmin': src.get('G', 0), 'strava': src.get('S', 0), 'stravaDupes': dupes},
        'acts': rows, 'prs': prs, 'race': race, 'vo2': vo2,
    }
    with open(os.path.join(ROOT, 'health-data.js'), 'w') as f:
        f.write('// Generated by tools/build_health.py — do not edit by hand.\n')
        f.write('window.HEALTH = ' + json.dumps(data, separators=(',', ':')) + ';\n')
    print(f"{len(rows)} activities ({src.get('G',0)} Garmin, {src.get('S',0)} Strava-only, {dupes} Strava duplicates skipped)")
    print('PRs', prs); print('race', race); print('vo2', vo2)

main()
