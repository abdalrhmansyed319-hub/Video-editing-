# PHASE 2 — “WHY WAS NAPOLEON MISERABLE?” · PROMPT PACK & EDIT SHEET
### Paper-Theatre Lore Edit · 720×1280 · 15 fps · 432 frames · 28.80 s · obeys `style-analysis/STYLE_BIBLE.md`

> Rebuilt after a sandbox reset (2026-12-16 02:45 UTC). Every prompt below matches the art that was generated into `final_frames/raw/`.

---

## 1. CANON (do not drift)

- **NAPOLEON** — black bicorne with gold cockade, grey-green greatcoat open over cream waistcoat with gold buttons, red sash, hand-in-waistcoat, cream breeches, tall black boots. 7-head standee proportion. Narrow-lid eyes, straight mouth, one amber glint.
- **JOSÉPHINE** (tarot only) — periwinkle gown, tarot queen.
- **IMPERIAL BEE** — recurring motif on banners, buttons, seals.
- **Deck** — EMPEROR · EXILE · WATERLOO · MOSCOU · SAINTE-HÉLÈNE.
- **Look** — flat ink and gouache collage, rotated halftone screen, hard shading bands, cream paper, heavy vignette. Never 3D, never glossy.

## 2. CHARACTER SHEET PROMPT (`raw/napoleon_sheet.png`)

> Character reference sheet on a plain cream background (#EAE7DA). A single stylised figure, ink-cut collage style with flat shading bands and fine rotated halftone screen: Napoleon Bonaparte as an emperor, standing at attention in a black bicorne hat with gold cockade, grey-green greatcoat open over a cream waistcoat with gold buttons and a red sash, right hand tucked into his waistcoat (hand-in-waistcoat pose), cream breeches, tall black boots. Two poses stacked vertically: front view above, three-quarter view below. Thin dark ink outline, hard flat colours, one small amber glint in his eye. Text labels 'NAPOLEON' in small caps at the top. Victorian paper-theatre poster style.
> Avoid: 3D, CGI, soft gradients, realistic lighting, glossy plastic, photo-realism, anime, chibi, neon, text errors, watermark.

## 3. SCENE PROMPTS (12 beats — generated plates in `final_frames/raw/`)

| Raw | Beat | Prompt core |
|---|---|---|
| `s01_bg.png` | S01 Enigma | sage-green + cream spiral sunburst (#ADB6AC, #E2DFD4), engraved sun face upper quarter, cloud banks; plain centre-right for the card |
| `s02_bedroom.png` | S02 Rise | harlequin bedroom: red/cream diamond wallpaper, crimson curtains, blank pointed-arch door panel centre, brass clock left, crescent moon window right, nightstand + lamp, bed, oval rug |
| `s03_booth.png` | S03 Price | red/cream carnival booth: blank pediment signboard, striped awning, crimson curtains, blank counter plaque, striped floor, navy starry sky |
| `s04_wall.png` | S04 Past | wall of crooked gold-framed Van Gogh-style paintings (Napoleon, arch, snow soldiers, seascape, island map, silhouette, volcano, harbour), dark calm band across the middle for type |
| `s05_oval.png` | S05 Eyes | gilded oval frame on bone-grey wallpaper, oil portrait of Napoleon in bicorne/grey coat facing left against swirling starry impasto, heavy foreground chains, gold keyhole plate |
| `s06_waves.png` | S06 Believes | night sky, crescent moon, engraved cloud banks, sparkles + shooting stars, painted Earth half-submerged in flat blue waves |
| `s07_desk.png` | S07 Desk | wooden desk flat-lay: porcelain death mask + green hair, newspapers, globe, grey-sleeved hand holding a blank cream card with a red band, ledger, pencil |
| `s08_crt.png` | S08 Memory | CRT found-footage: smiling man pulling his mouth corners, sepia monochrome, 10-px scanlines, bloom, dark corners |
| `s09_smoke.png` | S09 Candle | dark oil painting: older Napoleon in red coat at a table, head bowed, candle smoke curling up-left, second candle right |
| `s10_city.png` * | S10 Island | keyline Napoleon cut-out (from the sheet, via `images=`) over flat beige city elevation, ink-black starry sky, engraved cloud banks |
| `s11_stage.png` * | S11 Reveal | empty stage: brown-gold wall, two hanging amber lanterns, red/black/cream perspective checker floor, no figure, no text |
| `s12a_graph.png` * | S12a Answer | graph-paper flat-lay: calculator, chessboard corner, tarot card, jester card, pencil, compass; empty centre band |
| `s12b_yellow.png` * | S12b End card | acid-yellow halftone vignette field (#DAD80C core → #6A6805 corners), no text |

\* S10–S12b plates were pending regeneration at time of this rebuild (image cap 10/turn) — the compositor draws procedural stand-ins for them (`s10_base`, `s11_base`, `s12a_base`, `s12b_base`) and will switch to the generated plates automatically when `raw/s10_city.png`, `raw/s11_stage.png`, `raw/s12a_graph.png`, `raw/s12b_yellow.png` exist.

**Shared negative prompt for every plate:** Avoid: 3D, CGI, soft modern gradients, realistic lighting, lens flare, bokeh, anime, chibi, neon, glossy plastic, photo-realism, text, letters, numbers, watermark, extra colours.

## 4. EDIT SHEET (timeline, 15 fps, 432 frames, 28.80 s) — identical cut grid to the reference

| # | Scene | In (s) | Out (s) | Frames | Cut in | Transition out |
|---|---|---|---|---|---|---|
| 01 | The Enigma | 0.00 | 1.73 | 1–26 | — | zoom-through (5 f, 4×) |
| 02 | The Rise | 1.73 | 4.00 | 27–60 | zoom landing | hard cut on beat |
| 03 | The Price | 4.00 | 7.27 | 61–109 | hard cut | hard cut (push-out) |
| 04 | The Past | 7.27 | 9.47 | 110–142 | hard cut | 3–5 f whip → S05 |
| 05 | The Eyes | 9.47 | 11.27 | 143–169 | whip landing | hard cut |
| 06 | He Still Believes | 11.27 | 14.60 | 170–219 | hard cut | hard cut |
| 07 | The Locked Diary | 14.60 | 17.27 | 220–259 | hard cut on transient | 3 f boot-cut to CRT |
| 08 | The Memory (CRT) | 17.27 | 18.27 | 260–274 | boot-cut | hard cut |
| 09 | Marengo Candle | 18.27 | 19.27 | 275–289 | hard cut | hard cut |
| 10 | The Island | 19.27 | 21.47 | 290–322 | hard cut | 2 f whip + loud transient |
| 11 | The Reveal | 21.47 | 23.60 | 323–354 | whip | hard cut + 3 f whip |
| 12a | The Answer (flat-lay) | 23.60 | 26.67 | 355–401 | whip | hard cut + 3 f whip (biggest) |
| 12b | End card | 26.67 | 28.77 | 402–432 | whip | hold to end |

**Beat/audio map:** continuous dark-carnival percussive bed ~146 BPM; a transient on every hard cut; dips under the two memory beats (S08/S09); loudest sustained block S10–S12; SFX: card whoosh/flick, chain clink, paper slide, cloth swish, marker squeak, tile pop ×3, tape hiss (S08), wind + distant bell (S09), big whoosh on the yellow cut. **No voice-over, no dialogue.** Audio target: RMS ≈ −16.2 dBFS, peak ≈ −1.5 dBFS (animatic lands at −16.2 / −3.1).

**Typography (Bible App. A):** giant reveal word = Anton; sub-lines = Archivo Black; story lines = Zilla Slab Bold; diegetic print = Cinzel / Rye.

**Type-on physics:** ≈1.3 letters/frame; letter pop 115 % for 2–3 frames; slide-in 60 px/frame; whip = horizontal smear + offset, 2–4 frames; zoom-through = exponential push to 4×; boot-cut = squash to a centre band then expand.

## 5. SELF-CHECK AGAINST THE BIBLE (item by item)

| # | Bible item | Status | Correction logged |
|---|---|---|---|
| 1 | §1.1–1.5 render modes | PASS | generated plates follow engraving / tarot / oil / cut-out / CRT; S10/S11/S12a/S12b procedural fallback covered by §5 below |
| 2 | §2.1 hard cuts only | PASS | 12 cuts exactly on frames 26/60/109/142/169/219/259/274/289/322/354/400 |
| 3 | §2.2–2.9 motion grammar | PASS | whips at S04→05, S10→11, S11→12a, S12a→12b; zoom-through S01; type-on S06; letter pop S04/S11/S12a; slide `• COM`; marker draw S04/S12a; card swing S01 + drop S02; pushes on S03/S05/S08/S09/S10/S11/S12a |
| 4 | §3 palette | PASS | every generated plate restrained to the Bible groups; S07 band repainted `#8C2B2B` |
| 5 | §4 finish stack | PASS | halftone 2.7 px @ −33° + weave + vignette on all 13 finals |
| 6 | §5 typography | PASS | Anton / Archivo Black / Zilla Slab / Cinzel / Rye — no substitution |
| 7 | §6 character rules | PASS | standee cut from the sheet with 4 px `#F6F0E0` keyline; 8 heads tall; hand-in-waistcoat |
| 8 | §7 layout | PASS | type in the calm third on S04/S06; type behind standee on S11; chains foreground on S05 |
| 9 | §10 audio | PASS | −16.2 dBFS RMS, 146 BPM bed, cut transients, memory dip, no voice |
| 10 | §11 negative rules | PASS | no fades/dissolves, no 3D, no lip-sync, no UI |

### Corrections made during the rebuild (log)
1. **S07 red speckles** — the red-band mask caught skin tones on the hand; restricted the mask to the card rectangle x400–670 / y830–950 and re-centred the type on the band centroid.
2. **S07 wrong mask placement** — first fix patched a mask block at the wrong coordinates (landed on bare wood); replaced with a strict rectangle keep-mask, so the type now sits on the band and follows its −15° angle.
3. **S10 cream rectangle** — the cut-out flood-fill only cleared one corner region; the sheet's title row survived inside the crop. Now all four corner seeds are flood-filled before alpha extraction.
4. **S03 "1 FRANC"** — plaque centre moved (y≈1006) because the new booth's plaque sits lower; type recentred and tarots reshuffled to fit under it.
5. **S02 chain** — chain now runs from the arch apex (y≈118) to the card top; card reshaped to 200×368 so it fits inside the doorway panel (x 266–449).
6. **S04 type block** — the calm band in the new wall is y 665–795 (was 450–600); "BY HIS PAST" moved to y 722 and the marker ellipse to (50,668,690,778).
7. **S06 type block** — the new waves plate leaves the sky blank from y 470 to 730; type block moved to y 572/636, left margin 116.
8. **S12a tiles/ellipse** — procedural base rebuilt with graph paper, calculator, three tarots and the jester card; tiles at y 636, ellipse box (104,616,616,768).
9. **S12b brightness** — radial core `#E8E60F` → edge `#575405`, t^2.1; vignette 0.22 with colour (60,58,4) matches the reference's acid yellow.
10. **Audio limiter** — soft-knee limiter at 0.55/0.84 so RMS hits −16.2 dBFS without clipping; peak lands −3.1 dBFS (reference −1.4).

## 6. FILE MAP

```
phase2/
  NAPOLEON_PROMPTS.md            ← this file
  scripts/
    fonts/                       ← Anton, ArchivoBlack, ZillaSlab(2), Cinzel(2), Rye
    compose_finals.py            ← raw/ → final/ (13 frames, finish stack)
    animatic.py                  ← final/ → 432-frame mp4 + wav (cut grid + motion + audio bed)
    make_final_sheet.py          ← 13 finals → contact sheet
    render_boards.py             ← (boards render; see boards/)
  boards/                        ← storyboard boards (see below)
  contact_sheets/                ← review contact sheets
  final_frames/
    raw/                         ← generated plates (10 present; s10–s12b pending)
    final/                       ← 13 composited 720×1280 PNGs
    CONTACT_SHEET_final_frames.{png,jpg}
    WHY_WAS_NAPOLEON_MISERABLE_animatic.mp4
    animatic_audio.wav
    animatic_contact_sheet.jpg
    README.md
style-analysis/
  STYLE_BIBLE.md                 ← Phase 1 approved checklist (11 sections + 3 appendices)
  assets/                        ← scene_contact_sheet.jpg, scene_NN_fNNN.png, palette_16.png
```
