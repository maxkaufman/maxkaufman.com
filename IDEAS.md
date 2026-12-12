# maxkaufman.com — Brainstorm

## Landing page concepts (pick one as the "hero")

1. **Particle name** *(the starter build uses this)*: thousands of particles form "MAX KAUFMAN". Your cursor pushes them apart and they drift back. Clicking sets off a shockwave.
2. **Explorable room**: a small 3D room (Three.js / React Three Fiber). Each object opens a section: the laptop is Projects, the bookshelf is Writing, the phone is Contact.
3. **Terminal OS**: the site looks like a retro desktop or shell. Visitors type `ls`, `cat about.txt`, `open projects` and find hidden commands.
4. **Infinite canvas**: a pannable, zoomable board (like Figma) with your life scattered on it: photos, projects, notes. Zoom in to see more detail.
5. **Generative self-portrait**: an art piece that looks different on every visit, seeded by the time of day, the visitor's location and the weather.
6. **Scroll story**: a scroll-driven narrative (GSAP ScrollTrigger) where the page morphs as you move through chapters of who you are.

## Interactive features to sprinkle in

- `⌘K` command palette to jump anywhere, with easter-egg commands
- Live status, e.g. "Max is currently: 🏃 on a run / 💻 coding / 😴 asleep" (could pull from Garmin, Spotify or GitHub)
- "Now playing" widget from Spotify
- Visitor guestbook or wall where people leave a doodle or a note
- Live cursors: see other visitors moving around in real time (Liveblocks / PartyKit)
- Konami code easter egg
- Light/dark mode that follows real sunrise and sunset
- A mini game as the 404 page
- An "Ask Max" AI chatbot trained on your bio and writing
- Sound design: subtle clicks and ambient audio, with a mute toggle

## Sections

- Hero / landing
- About (short, personality-first)
- Projects / work
- Writing / blog / thoughts
- "Now" page: what you're focused on this month
- Contact / socials

## Tech stack options

| Option | Good for |
|---|---|
| Plain HTML/CSS/JS *(starter)* | Fastest start, zero build, deploy anywhere |
| **Astro** | Content-heavy site plus interactive islands, very fast |
| Next.js + React Three Fiber | Heavy 3D or app-like interactivity |
| SvelteKit | Smooth animations with little code |

Hosting: **Vercel**, **Netlify** or **Cloudflare Pages**. All are free, deploy on every git push, and can point `maxkaufman.com` at the site.

## Next decisions

- [ ] Which hero concept?
- [ ] Vibe: minimal and elegant / playful and weird / techy and hacker?
- [ ] Which sections in v1?
- [ ] Register or connect the `maxkaufman.com` domain
