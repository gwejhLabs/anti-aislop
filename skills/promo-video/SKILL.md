---
name: promo-video
description: Make a 60-90 second promo video for a dev tool or programming language that holds viewers to the end, with real code on screen, burned-in captions, and programmatic animation instead of static slides.
---

# Promo video for a dev tool

Use for a promo, launch, or content video about a dev tool or programming
language, 1-2 minutes, for social feeds or a project page. Run the
anti-aislop checker on every text written for the video before rendering:
`python3 tools/check.py --score <file>`.

## Format first

- Facebook content means vertical 9:16, 1080x1920. A landscape cut is a
  second export for GitHub or YouTube, never the only version.
- Keep text inside the middle band. The bottom quarter carries Facebook
  buttons and the description; the top carries search and profile chrome.
- Target 60-90 seconds. Longer only when every beat earns its seconds.

## Retention rules

1. Frame one is already moving and already says something. No logo intro,
   no slow fade-in, no "halo semuanya".
2. Hook in the first 3 seconds, three channels at once: a visual that is
   mid-action, a spoken claim with stakes, and the same claim as on-screen
   text in 5-7 words. Most viewers watch muted; the text hook is the hook.
3. Result first, process second. Open with the finished thing working
   (terminal output, the binary running), then show how little code it took.
4. Open a loop in the hook and close it last. Pose the question early
   ("satu file, tanpa install apa-apa?"), answer it at the end. Never
   answer it in the middle and keep talking.
5. Pattern interrupt every 2-4 seconds: hard cut, punch-in zoom, code
   morph, caption pop, sound sting. Vary the interval; a metronome reads
   as boredom. No static hold longer than 3 seconds.
6. Captions burned in, always. 3-5 words per line, two lines max, big
   bold sans, high contrast, word-highlight if the tool supports it.
   Caption text matches the voice word for word.
7. One idea per beat, one beat per claim. A claim without something
   visible proving it gets cut or gets footage.
8. End on a loop: the last frame matches the first frame or the last line
   feeds the first line, so a replay starts without a seam. Put the call
   to action before the loop point, not after it.
9. Music under the voice, ducked hard. Sound effects land on cuts and
   typing, not everywhere.

## Code on screen

- Show the smallest snippet that makes the point. Viewers cannot scroll
  back or copy; the full code lives in the post text or the repo.
- Reveal code line by line or morph one version into the next so changed
  tokens move. Typing at human pace with a visible cursor beats a wall of
  code appearing at once.
- Terminal shots show the real command and real output. Record or render
  the actual run; never fake output, never invent a benchmark number.
- Font size readable on a phone at arm's length. If a line needs squinting,
  the snippet is too long.

## Stack choice

Checked January 2027; re-verify license and release before installing.

| Tool | Write | License | Fit |
| --- | --- | --- | --- |
| HyperFrames | HTML, CSS, GSAP | Apache-2.0 | First pick. Plain web tech, agent-friendly, headless Chrome + ffmpeg render. |
| Revideo | TypeScript scenes | MIT | Headless render from code, fork of Motion Canvas. |
| Remotion | React components | Remotion License, free up to 3 people | Biggest ecosystem and ready code components (Remocn, MIT). License is the catch once a team grows past 3 people. |
| Motion Canvas | TypeScript generators | MIT | Vector explainers synced to voice-over, but rendering goes through its editor; awkward headless. |
| Manim | Python scenes | MIT | Math and diagrams. Wrong tool for a product promo. |
| Pillow + ffmpeg | Python frames | already installed | Fallback only. Proven to render, but slides with zoom read as static. |

Render cost warning: every browser-based tool screenshots each frame in
headless Chrome. On a small machine, render 720x1280 at 24-30 fps first,
check one scene end to end, then scale up. Never start a full 1080x1920
render untested, and keep renders off machines running production
services.

## Script shape, 60-90 seconds

Budget beats before writing lines. Worked example for a small language with a `.gw` file format;
adjust claims to what is proven in the current release:

- 0-3s Hook: terminal already running the program. Text: "Satu file. Tanpa
  install apa-apa." Voice opens the loop.
- 3-10s Pain: the old way, shown not described. Dependency install, config
  files stacking up, error with no line number.
- 10-25s Reveal: the .gw file types itself, line by line. `gw` runs it.
  Output appears.
- 25-45s Proof beats, one claim each with footage: build to one static
  binary and run it elsewhere; an error that names file and line; the same
  binary on phone and server.
- 45-60s Close the loop: back to the opening terminal shot, now explained.
  Name, .gw, GitHub address on screen long enough to read.
- 60-90s only if needed: one more proof beat or a short demo, never a
  feature list read aloud.

Write the voice script at speaking pace, about 150-170 words per minute in
Indonesian. Read it aloud in your head; a line that needs a breath in the
middle gets split.

## Build order

1. One testable sentence for the video: who watches, what they remember,
   what they do next.
2. Beat sheet with seconds, on-screen text, voice line, and visual per beat.
3. Voice first (TTS), timed. Animation syncs to the voice, not the reverse.
4. One scene rendered and checked on a phone-sized preview, muted. If the
   muted version does not make sense, captions or hook are wrong.
5. Full render, then watch the export start to finish before delivering.
   Check captions against voice, safe zones, loop seam, loudness.
6. Deliver for review before posting. Publishing is a separate approval,
   and each platform post is approved on its own.

## Sound design

Sound carries the cuts a muted viewer cannot hear and a listening viewer
feels. Plan it on the beat sheet, next to the visual per beat.

- **Whoosh on transitions.** A short air sweep under every hard cut or
  slide, timed so its peak lands on the cut frame, not after it.
- **Pop or click on appearance.** Text, captions, and code lines land
  with a soft pop or click. One sound family for the whole video; a new
  effect per element reads as a toy.
- **Typing sound under code.** Keystrokes follow the code reveal, a few
  per line rather than one per character, and stop when the line lands.
  A terminal run gets one enter-key clack, then silence for the output.
- **Sting on hook and ending.** A short musical hit under the hook claim
  and the same hit, resolved, under the closing line. The pair brackets
  the video and makes the loop point audible.
- **Music under the voice, ducked.** Background music sits well below
  narration and ducks further while the voice speaks. If a word competes
  with the track, the track loses. Check the mix on a phone speaker, not
  only on headphones.
- **Licence-clean sources only.** Use SFX and music whose licence allows
  commercial posting, and record the source and licence next to the
  project files. A sound ripped from another video is not a source.
- **Restraint.** Effects mark events; they do not fill space. A beat with
  no event gets no effect, and the narration stays the loudest thing in
  the mix from first frame to last.

## Anti-slop checklist

- [ ] First frame moving, hook text readable muted.
- [ ] Every claim shown with real code, real terminal, or real output.
- [ ] No invented numbers, no "fastest" without a measured benchmark.
- [ ] Captions match voice exactly, inside safe zones.
- [ ] No static hold over 3 seconds; interrupts vary in rhythm.
- [ ] Loop seam checked; call to action before it.
- [ ] SFX on cuts and appearances, music ducked under voice, licences recorded.
- [ ] anti-aislop checker run on script and on-screen text, score reported.
