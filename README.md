# maxkaufman.com

My personal, interactive corner of the internet.

## Run locally

No build step. Open `index.html` in a browser, or serve it:

```bash
python3 -m http.server 8000
```

Then visit http://localhost:8000.

## What's here

- `index.html`: the landing page, a 3D room built with Three.js. Click the laptop (projects), bookshelf (writing), poster (about), phone (contact), window (day/night), lamp, and the cat. Text lives in the `sections` object near the top of the script.
- `particles.html`: the first prototype, with the name drawn in particles.

## Ideas

See [IDEAS.md](IDEAS.md) for the brainstorm and roadmap.

## Health data

The Health section reads `health-data.js`, a snapshot built from Garmin (and later a Strava export).
Only workout-level facts are published: date, sport, distance, duration and source.

To refresh it (needs a valid Garmin login in `~/.garminconnect`):

```bash
~/.cache/uv/archive-v0/<garmin-mcp env>/bin/python tools/pull_garmin.py   # writes data-raw/garmin/ (not committed)
python3 tools/build_health.py                                            # add --strava <unzipped export> to merge Strava
```
