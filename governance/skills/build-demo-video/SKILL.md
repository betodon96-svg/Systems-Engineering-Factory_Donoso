---
name: build-demo-video
description: Produce a new edition of the product teaser video — real screens of the current version, a dark cinematic product-launch style in the company's own brand, on-screen text and a narration script in the client's language, original music — rendered frame by frame to 1080p. Use whenever the product has changed enough that the video should show it, or when a short video is wanted for prospects, partners or a presentation. For a full walkthrough, use build-walkthrough-video.
---

The video shows prospects what the product does. Its value is the same as the status deck's:
**it shows the real application as it is on the day it is made.** A mock-up, an invented figure
or a screen that no longer exists costs more than a missing scene. The first edition is the
model; its `source/` holds the tools this Skill runs. Rules state a property and its check
(`conventions.md` §5.2).

## 1. The edition folder

`communications/videos/<YYYY-MM-DD>-teaser/`, with:

- `<Product>-teaser-<YYYY-MM-DD>.mp4` — the video.
- `script.md` — the narration, one line per scene, with timings.
- `README.md` — what it shows, how it was made, how to regenerate it.
- `source/` — copied from the previous edition, then changed: `capture.js` (screens),
  `video.html` (timeline), `preview.js` (preview frames), `render.js` (frames → H.264),
  `music.py` (soundtrack), `mix.sh` (final mix), `check.py` (consistency check), `shots/`
  (screens and the element boxes the camera moves to).

Previous editions are never edited; they record what was shown on their date.

## 1b. Two formats

- **Teaser** (≈ 75 s): one idea per scene, still screens with camera moves — this Skill. The
  first teaser was judged by the owner "quite synthesized": actions such as report generation and
  manual capture appeared as screens, not as actions.
- **Walkthrough** (≈ 3–4 min): every function shown being used — `build-walkthrough-video`.

## 2. A fresh demo, today's code

**P1 — The screens are today's product on a fresh demo whose history ends yesterday.** A recycled
container loses its environment, database and `.env`: run the setup script, enable demo mode,
then rebuild the demo with a new password. Serve it in the public-demo configuration.
*Check:* the dashboard's last cut-off is yesterday; record the commit in the README.

**P2 — Only synthetic or pseudonymised data appears.** The demo banner stays visible in every
screen, and the closing card says so. *Check:* look at every screen in `shots/`; a test already
fails if a real identifier reaches the demo fixture.

## 3. Footage

**P3 — Every scene is a real screen, captured at 2× (3200×1800 from a 1600×900 viewport).**
Update `capture.js` for screens that changed or are new; it also records the boxes the camera
moves to (page pixels). *Check:* the run prints no missing-box line; a contact sheet of `shots/`
shows the right role and no error page.

## 4. Storyboard and timeline (`video.html`)

Each scene is `[start, end)` in seconds: headline on the left, the real screen floating on the
right, the camera moving between views of the page, green or red highlights on boxes.

**P4 — One idea per scene, readable without sound.** Kicker, at most three headline lines, one
accent word; a scene lasts at least 4.5 s. Text in the client's language and register.
*Check:* read the preview contact sheet (step 5) as if muted.

**P5 — Our brand, nobody else's.** "Product-launch" styling (dark stage, large type, slow camera
moves, glow) is a look, not a brand: use the company's colours, logo and typeface; never another
company's colour, logo or name. *Check:* `check.py` fails on known third-party marks; look at the
end card.

**P6 — Scene timings agree everywhere.** The music's pulses and the voice placements follow the
scene starts. *Check:* `check.py` compares the timeline, the music's cut list and the mix's voice
starts, and also that every screen and box named exists and every narration line fits its scene
(≈ 2.5 words per second). It must print its all-clear; it was verified to fail on a planted
mismatch, a missing box and an over-long line.

## 5. Preview, then render

**P7 — Every scene was looked at before the full render.** `preview.js <dir> <one time per
scene>` writes frames and a contact sheet. *Check:* no headline touches the screen window, no
screen is cropped wrongly, highlights land on their element. (The first edition moved the window
right after a headline nearly touched it.)

**P8 — The render is deterministic and complete.** `render.js` draws `render(t)` per frame
(30 fps) and pipes JPEGs into ffmpeg (H.264). *Check:* `ffprobe` shows 1920×1080, 30 fps,
duration = the timeline's.

## 6. Music

**P9 — Original, clean, at web loudness.** `music.py` synthesizes the score — no licensed music.
Nobody in the loop can listen, so check by measurement: *Check:* a spectrogram shows no
full-height stripes — the first edition had a bright noise swell at each scene change and had to
low-pass it twice; integrated loudness around −17 LUFS before the mix (the mix normalises to −15).

## 7. Narration (optional)

**P10 — The script exists even when the voice does not.** One line per scene, timed, in the
client's language. A video without voice is acceptable (the on-screen text carries it).

**P11 — Voice only from a source we may use.** In order of simplicity and licence clarity: the
owner's own recording; a free text-to-speech account (non-commercial terms — internal use only);
a paid voice service; an open-source voice if its host is reachable. An API key is entered only
through a secure credential form, never in chat, and never asked for again once declined.
*Check:* the mix reports the number of voice lines placed; listening is the owner's.

## 8. Mix, check, publish

**P12 — The published file is the checked file.** `mix.sh` → the final MP4. *Check:* `ffprobe`
(video + AAC audio, full duration); twelve frames sampled from the final MP4 into a contact
sheet and looked at.

Commit the edition folder (never `node_modules/`), index it, send the MP4 and the script to the
owner. A dev-log entry only if making it taught something no other record holds.
