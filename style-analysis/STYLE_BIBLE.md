# STYLE BIBLE — “Paper-Theatre Lore Edit” (reference promo, 720×1280)
### Phase-1 reverse-engineering checklist · every claim measured on the reference
*Reference: 28.80 s · 432 frames · 15 fps · 720×1280 · h264 · AAC*

> How to use: each section is a pass/fail checkbox list. A frame or edit that fails any **MUST** line is out of style. **Measured** values were taken from the reference frames/audio; **Target** is what a new piece in this style should hit.

---

## 1. RENDER MODES (the five looks that may appear)

- [ ] **1.1 Engraved collage** — flat ink-cut shapes with 2–3 hard shading bands, fine halftone screen, cream paper edge; no gradients inside objects.
- [ ] **1.2 Tarot / card plate** — cream card stock, 1–3 px dark inner rule, corner numerals in Cinzel, flat colour field with halftone texture.
- [ ] **1.3 Oil / painterly plate** — visible brush strokes for portraits & night skies; still flattened (no 3D lighting, no lens effects).
- [ ] **1.4 Cut-out standee** — a figure cut from another image, pasted with a **1–3 px cream keyline (#F6F0E0)**, ~7 heads tall, slightly larger than life; hard drop shadow, never soft.
- [ ] **1.5 CRT found-footage** — only for a single 1-second memory beat: scanlines ≈ 10–11 px apart, umber/sepia cast, bloom, no UI chrome.
- [ ] **MUST NOT**: 3D/CGI, glossy plastic, neon glow, realistic lighting, lens flare, bokeh, anime/chibi, extra hues, unplanned glitch, VHS tracking, soft gradients on objects.

## 2. MOTION GRAMMAR (15 fps, every move is on the 1s)

- [ ] **2.1 Hard cuts only** — 12 cuts in 28.8 s; no dissolves, no fades between scenes.
- [ ] **2.2 Whip transitions** — 2–4 frame horizontal shear/smear bridging an outgoing and incoming scene; applied only at the 4 designated cuts (see §4).
- [ ] **2.3 Zoom-through** — a 4–5 frame exponential push into a circular eye/sun motif to exit S01; hard landing in the next scene.
- [ ] **2.4 Letter-by-letter type-on** — ≈ 1.3 letters per frame, white/cream fill, hard offset shadow.
- [ ] **2.5 Letter pop** — newly appearing letters are 115 % size for 2–3 frames, then settle.
- [ ] **2.6 Slide-in** — secondary sub-lines/CTAs slide in at ≈ 60 px/frame with ease-out.
- [ ] **2.7 Marker draw-on** — a red grease-pencil ellipse (5–7 px, `#C2303E`) is drawn over 3–7 frames with a 1.3-turn overshoot loop.
- [ ] **2.8 Card swing / drop** — cards rotate into frame (S01) or drop on a drawn chain with 2–3 frames of settle bounce (S02).
- [ ] **2.9 Push-in** — slow 2–6 % linear zoom over a scene to keep stills alive.
- [ ] **MUST NOT**: fades, cross-dissolves, motion-blur camera shake, Ken-Burns pans on text, lip-sync, rigged character animation.

## 3. PALETTE (hex, measured from the reference)

| Group | Values |
|---|---|
| Ink / neutral | `#0B0908`, `#141213`, `#1D1B18`, `#322E2B`, `#494542`, `#7C7974`, `#9C9B94`, `#BEBEB5`, `#E6E4DF`, `#F1ECEB` |
| Cream / paper | `#EAE7DA`, `#DCD1C1` (newsprint), `#F3ECDC` (mask) |
| Sage + sun | `#ADB6AC`, `#E2DFD4`, `#CE985F` |
| Crimson / harlequin | `#8A1F23`, `#972E30`, `#3F1E1F`, `#7E201E`, `#6A3A38` |
| Tarot | `#D15E5F`, `#E8B866`, `#BFBFD9` |
| Gold / wood | `#8D663B`, `#B08D58`, `#5A3F26`, `#7A4832`, `#44281B` |
| Night / waves | `#0D1018`, `#255FAB`, `#122243`, `#306ACF`, `#20598F`, `#657885` |
| City / checkers | `#0A0A0A`, `#86725A`, `#B8B3AC`, `#C0BCA2`, `#150909` |
| Lantern / wall | `#AF822F`, `#814E11`, `#815013` |
| Graph / tiles / marker | `#E5E7E7` paper, `#B9D6D2` grid, `#161566` tile, `#8A8BD8` tile type, `#C2303E` marker |
| End-card yellow | `#DAD80C` centre → `#6A6805` corners |
| Accents | earth `#6B7577/#647834`, CRT `#12120F/#AA765D`, smoke `#0D0B09`, coat `#643431/#BFB19F` |
| Transcribed palette (k-means 16) | `#0B0908 #141213 #2A1B15 #1A1F31 #322E2B #48281D #494542 #713C2B #2A5799 #6B614F #8C870B #7C7974 #CECB0D #9C9B94 #BEBEB5 #E6E4DF` |

- [ ] **3.1** Base is ink/cream; one saturated accent per scene (S01 cream-sage, S03 crimson, S06 blue-night, S12 yellow graph→yellow).

## 4. GLOBAL FINISH STACK (apply to EVERY frame, same settings)

- [ ] **4.1 Halftone print screen** — period ≈ 2.7 px, angle −33°, amplitude ≈ ±4.5 % luminance.
- [ ] **4.2 Paper weave** — faint diagonal grain ≈ 6–9 px.
- [ ] **4.3 Radial vignette** — corners ×0.28–0.67 of centre luminance (typographic bright scenes 0.6–1.4; dark plates ≤0.5).
- [ ] **4.4 Film gate** — no frame border, no letterbox, no safe-area bars.

## 5. TYPOGRAPHY (Bible Appendix A)

- [ ] **5.1 Giant reveal word** — Anton (condensed grotesque), cap height ≈ 224 px @ 1280.
- [ ] **5.2 Sub-line** — Archivo Black, cap heights 40–93 px (`EDITORS` 93, `BY HIS PAST` 66, tile 40, CTA 59).
- [ ] **5.3 Story / poetic line** — Zilla Slab Bold small caps 50–66 px (`HE STILL BELIEVES` 50).
- [ ] **5.4 Diegetic print** — Cinzel (titles, plaques), Rye wood-type (signboards).
- [ ] **5.5 Treatment** — cream/white fill, hard 3–5 px dark offset shadow, no outline glow.

## 6. CHARACTER & WORLD RULES

- [ ] **6.1** Heroes are flat standees/cut-outs (7–8 heads, shoulders ≈ 380 px, head ≈ 115 px at 1280 px height).
- [ ] **6.2** Eyes ≤ ¼ face width, narrow lids, straight mouth; single amber glint `#D8A34E` in one eye.
- [ ] **6.3** Props are paper: cards, tarots, tickets, newspaper, diegetic signage — never 3D renders.
- [ ] **6.4** Same character design across all scenes (bicorne, grey coat, hand-in-waistcoat = Phase 2 canon).

## 7. LAYOUT / COMPOSITION

- [ ] **7.1** Single subject per poster frame, centred or on a third; text block in the calm third.
- [ ] **7.2** Hero type sits *behind* standees / *in front* of flat-lay (match the reference layering).
- [ ] **7.3** Foreground frame elements (chains, wires, curtains, table edges) can overlapping-crop the subject.
- [ ] **7.4** Margins ≥ 28 px; no type touching the frame edge.

## 8. SCENE GRID (13 beats — identify each by its poster)

| # | Beat | Key signifiers | Reference corner/centre |
|---|---|---|---|
| 1 | Enigma | sage spiral, engraved sun, jester card | 1.82 (bright) |
| 2 | Rise | harlequin wall, clock, moon, card on chain | 0.62 |
| 3 | Price | EMPIRE booth, 1 FRANC plaque, 3 tarots | 0.50 |
| 4 | Past | framed painting wall, “BY HIS PAST”, red ellipse | 0.48 |
| 5 | Eyes | oval gold frame portrait, chains | 0.58 |
| 6 | Believes | night waves, Earth, “HE STILL BELIEVES” | 1.47 |
| 7 | Desk | mask, newspapers, hand, card | 0.42 |
| 8 | Memory | CRT smile (1 s) | 0.20 |
| 9 | Candle | painted smoke, candle portraiture (1 s) | 0.27 |
| 10 | Island | keyline standee vs flat city | 0.29 |
| 11 | Reveal | checker floor, lanterns, giant word | 1.39 |
| 12a | Answer | graph flat-lay, tiles, red ellipse | 0.03 |
| 12b | End card | acid yellow, CTA | 0.87 |

## 9. EDIT SHEET (timeline, 15 fps, 432 frames, 28.80 s)

| # | Scene | In (s) | Out (s) | Frames | Out transition |
|---|---|---|---|---|---|
| 01 | Enigma | 0.00 | 1.73 | 1–26 | zoom-through 5 f |
| 02 | Rise | 1.73 | 4.00 | 27–60 | hard cut |
| 03 | Price | 4.00 | 7.27 | 61–109 | hard cut |
| 04 | Past | 7.27 | 9.47 | 110–142 | 3–5 f whip → 05 |
| 05 | Eyes | 9.47 | 11.27 | 143–169 | hard cut |
| 06 | Believes | 11.27 | 14.60 | 170–219 | hard cut |
| 07 | Desk | 14.60 | 17.27 | 220–259 | 3 f boot-cut → CRT |
| 08 | Memory | 17.27 | 18.27 | 260–274 | hard cut |
| 09 | Candle | 18.27 | 19.27 | 275–289 | hard cut |
| 10 | Island | 19.27 | 21.47 | 290–322 | 2 f whip + transient |
| 11 | Reveal | 21.47 | 23.60 | 323–354 | hard cut + 3 f whip |
| 12a | Answer | 23.60 | 26.67 | 355–401 | hard cut + 3 f whip (biggest) |
| 12b | End card | 26.67 | 28.77 | 402–432 | hold to end |

## 10. AUDIO (measured)

- [ ] **10.1** Continuous percussive bed ≈ 146 BPM, dark-carnival colour; no voice-over, no dialogue.
- [ ] **10.2** RMS ≈ −16.2 dBFS, peak ≈ −1.5 dBFS; 2-second blocks −13.8 … −19.2 dBFS.
- [ ] **10.3** A transient on every hard cut; dip under the two memory beats (S08/S09); loudest sustained block S10–S12 (≈ −14 dBFS).
- [ ] **10.4** SFX set: card whoosh, chain clink, paper slide, cloth swish, marker squeak, tile pop ×3, tape hiss (S08), wind + distant bell (S09), big whoosh on the yellow cut. SFX ≤ 120 ms.

## 11. NEGATIVE RULES (auto-fail)

- [ ] No 3D, CGI, glossy plastic, photo-realism, lens flare, bokeh, film grain beyond §4.
- [ ] No anime/chibi; no extra hues outside §3.
- [ ] No fades, dissolves, or cross-blends between scenes.
- [ ] No lip-sync, no rigged animation, no character walk cycles.
- [ ] No voice-over, no dialogue, no UI chrome over the video.

---

## Appendix A — Font stack (all free, all in `phase2/scripts/fonts/`)
Anton · Archivo Black · Zilla Slab (Regular/Bold) · Cinzel (Regular/Bold) · Rye.

## Appendix B — Measured type sizes @ 1280 px
JOKER 224 · EDITORS 93 · BY HIS PAST 66 · HE STILL BELIEVES 50 · tile 40 · CTA 59 · cap line ~26–46 for diegetic labels.

## Appendix C — Rebuild & assets
- Stills / contact sheet / palette: `style-analysis/assets/` (`scene_contact_sheet.jpg`, `scene_NN_fNNN.png`, `palette_16.png`).
- Re-measure audio: RMS −16.2 dBFS, peak −1.4 dBFS, dur 28.77 s, onsets ≈ 136, median IOI 0.12 s, blocks −13.8 … −19.2 dBFS.
- FFT halftone probe (reference): dominant period ≈ 33–60 px at coarse scale; fine screen ≈ 2.7 px @ −33° from earlier frame-diff measurement (used by the compositor).
- Rebuild fonts from `@fontsource/*` woff2 via fontTools (see Phase-2 README).
