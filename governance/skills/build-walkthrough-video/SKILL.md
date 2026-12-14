---
name: build-walkthrough-video
description: Produce a new edition of the product walkthrough video — every function of the software shown in use (cursor, typing, clicks, the result), recorded step by step from the real app on a fresh demo, with chapter titles and captions in the client's language, the company's brand and original music, rendered frame by frame to 1080p. Use when prospects, partners or the team need to see what the product does in detail, or when the last walkthrough no longer shows it. For a short teaser, use build-demo-video.
---

The walkthrough answers "what does it do, exactly?" by doing it. Its value is the same as the
teaser's and the status deck's: **the real application, as it is on the day it is made** — here,
also its real behaviour: every record created on screen exists in the demo afterwards. The first
edition is the model; its `source/` holds the tools this Skill runs. Rules state a property and
its check (`conventions.md` §5.2). What it shares with the teaser (brand, music, render, mix) is
in `build-demo-video` and is not repeated here.

## 1. The edition folder

`communications/videos/<YYYY-MM-DD>-walkthrough/`, with the MP4, `README.md` (what it shows,
the **coverage table**, how to regenerate it) and `source/`, copied from the previous edition
then changed:

| File | Does |
|---|---|
| `record.js` | Drives the real app with browser automation; after each step saves a 2× screenshot (1600×900 viewport) and the cursor point → `recording/` + `recording.json`. `node record.js <password> recording <today> [from-chapter]` |
| `assemble.py` | Recording → timeline `timeline.json`: step durations, camera targets, captions, chapter starts |
| `video.html` | Plays `timeline.json`: `render(t)` (async) draws one frame — window, camera, cursor, click ripple, chapter header and title card, caption; intro, phone and end cards |
| `preview.js` | Frames at chosen times + contact sheet |
| `render.js` | Frames → H.264 (30 fps) |
| `music.py` | Original soundtrack, timed from `timeline.json` |
| `mix.sh` | Picture + music, loudness −15 LUFS |
| `check.py` | Consistency check (P8) |

`recording/` (≈ 100 MB of screenshots) is git-ignored: it is regenerated, never edited. Commit
`timeline.json`, so the video can be audited against its timeline. Previous editions are never
edited.

## 2. Storyboard: the coverage table first

**P0 — Every function a user can use appears, as an action with its result, or is listed as not
shown.** Before touching the recorder, list the functions from the app itself — every navigation
entry, every form and button (grep the templates for forms, collapsible sections and buttons),
every role. Write the README's coverage table: function → chapter → what is seen. A function left
out gets a row "not in this edition" with the reason. An action shows its cause and its effect:
the record in the list, the event in the audit log, the downloaded file **opened** (a CSV shown
as a table, the JSON inside a report archive shown formatted). *Check:* `check.py` fails if a
table row names a chapter that does not exist, or a chapter is missing from the table.

**P1 — One chapter per function group, ordered as a user meets them,** ending with the most
convincing thing (in the first edition: a simulated fault detected by the real engine, the alarm
on the dashboard). Each chapter has a title (≤ 4 words) and 1–5 captions; a caption is one
sentence in the client's language saying what is happening **and why it matters** (not "click
here"). *Check:* read the captions alone, in order — they must tell the story without the
picture.

## 3. Recording

**P2 — The recording starts on a fresh demo, and a full recording is one uninterrupted run.**
Recording changes the demo (it captures records, registers data, closes a day), so: rebuild the
environment if the container was recycled, reset the demo (≈ 1.5 min), serve it in the
public-demo configuration, and record from chapter 1. To debug the last chapters without
resetting, pass the chapter number and write to another folder — but the final recording is
always a full run on a reset demo. *Check:* `recording.json` has no step with an error
(`assemble.py` refuses to build if it does); the README records the product commit.

**P3 — The browser is the client's browser.** Launched with the client's language and locale
(browser flag, `LANG`, context locale and time zone): date fields then read in the local format.
The first attempt showed foreign-format dates; the context locale alone does not change them.
*Check:* a contact sheet of a form chapter shows the local date format.

**P4 — The recorder acts only through what a user sees.** Steps are click, type (captured
progressively, a screenshot every few characters), select, set (date fields, one step), attach a
file, go to a URL, pause. Lessons from the first edition: a collapsed form (`<details>`) must be
opened by clicking its summary — but check whether it is already open first, since some open
themselves (clicking closes them); a tab bar lives on its list page, not on the detail page;
scope selectors to their form, because pages hold several forms. Downloads are saved next to the
screenshots and opened in a viewer step. A document uploaded on screen is generated with the
demo's synthetic identifiers. *Check:* a contact sheet over `recording/*.jpg` shows every
chapter reaching its result and no error page.

## 4. Timeline and look

**P5 — The camera follows the action and every caption can be read.** `assemble.py`: a step that
changes the page (navigation, or a mean grey difference above a threshold) shows the whole page;
pointing, typing and clicking zoom on the cursor; a scroll cross-fades. Each chapter opens with a
1.3 s title card, during which the first step's action waits. A caption stays at least
max(2.8 s, words ÷ 2.6 + 0.8 s). The camera is a critically damped spring simulated frame by frame
from t = 0, so `render(t)` is deterministic. *Check:* `check.py` (reading time, chapters ≥ 4 s);
preview frames (P6).

**P6 — Every chapter was looked at before the full render.** About two preview frames per
chapter. *Check:* the cursor lands on what it clicks; zoomed frames are not cropped mid-field; the
title card does not hide a result; the caption matches the picture.

**P7 — Brand, music, render and mix as in `build-demo-video`** (P5, P8, P9, P12 there). One image
element per layer, swapped and decoded per frame (all screenshots at once would need ≈ 6 GB of
memory). The render takes tens of minutes for a 4-minute video: start it in the background and
write the README meanwhile.

## 5. Check and publish

**P8 — The published file is the checked file.** `check.py <final.mp4>` prints its all-clear — it
also compares the video's duration with the timeline. It was verified to fail on a renamed
chapter. Then `ffprobe` (1920×1080, 30 fps, AAC) and a contact sheet of frames sampled from the
final MP4, looked at.

Commit the edition (never `recording/`, `node_modules/`, audio stems or the silent video), index
it, send the MP4 to the owner. A dev-log entry only if making it taught something no other
record holds.

## 6. Narration (optional)

The first edition has none: the captions carry it. To add a voice, write one line per chapter in
a script timed from `timeline.json` and follow `build-demo-video` P10–P11.
