# maxkaufman.com — project rules

Single static `index.html` (Three.js room + panels), deployed by Cloudflare Pages from `main`
to https://max-kaufman.com. Every push to `main` goes live in about a minute.

## Standard: real 3D models, not primitives

Anything new placed in the 3D room uses a real 3D model (`.glb`), never hand-built boxes or cylinders.

- **Where to get models**, in this order: Kenney (kenney.nl, CC0), Quaternius (CC0), Poly Pizza (poly.pizza) CC0 models.
  CC-BY is fine when nothing CC0 fits, but it must be credited (below). Never use models with other licenses,
  ripped game assets, or anything branded.
- **Match the room's style**: low-poly, flat colors, no photo textures. Preview candidates side by side before choosing.
- **Store** the file in `models/` with a plain name (`treadmill.glb`) and add a row to `models/CREDITS.md`
  (file, model, author, license, source URL). Keep files small; most are under 50 KB.
- **Load** with the `model()` helper in `index.html`. It fits a model into a target box (`size`, `height` or
  `contain`), can pre-rotate (`pre`) or auto-align its long side (`align`), and hides the fallback (`old`)
  only once the model has loaded. Animated models: use the `onload` callback's `g.animations` with a
  `THREE.AnimationMixer` pushed onto `mixers`.
- **Exceptions**, which stay hand-built: surfaces that show live data or text (monitor ranks screen, treadmill/wall
  boards, clock, poster, globe texture, phone glow) and plain architecture (walls, floor, rugs, window frame).
- **Check** every swap in the browser from the home view and up close: right way round, sitting on the floor or
  desk, nothing floating or poking through walls, and clicks still open the right panel.

## Same idea for 2D

Card art (city and game scenes) is original illustration, never real game screenshots, logos or characters.

## Working with parallel sessions

Several sessions edit this folder at once. Before committing, run `git status`/`git diff` and commit only your
own changes (stage a copy of `HEAD` with your edits applied if another session has unsaved work in `index.html`).
