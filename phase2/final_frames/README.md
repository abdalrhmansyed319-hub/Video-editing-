# PHASE 2 — FINAL FRAMES + ANIMATIC (rebuilt 2026-12-16)
### “Why was Napoleon miserable?” · Paper-Theatre Lore Edit · 720×1280 · 15 fps · 28.80 s

> ⚠ This package was **rebuilt from scratch** after the sandbox reset at 02:45 UTC wiped the previous working copy. The Phase-1 measurements, style rules, prompts and edit plan were preserved in session memory and re-measured against the reference; the generated art and composites were regenerated fresh.

**How these were made**
1. **Raw art** (`raw/`): generated from `phase2/NAPOLEON_PROMPTS.md` — character sheet `napoleon_sheet.png` + 9 scene plates (`s01_bg` … `s09_smoke`). The four closing plates (`s10_city`, `s11_stage`, `s12a_graph`, `s12b_yellow`) are pending the next image-generation pass (per-turn cap); the compositor draws procedural stand-ins and will use the generated plates automatically when present.
2. **Compositor** (`../scripts/compose_finals.py`): resizes plates to 720×1280, sets typography in the Bible faces (Anton / Archivo Black / Zilla Slab Bold / Cinzel / Rye), cuts the Napoleon standee out of the sheet with a 4 px cream keyline, builds cards/tarots/marker procedurally, then applies the **one global finish stack**: rotated halftone (−33°, 2.7 px) + paper weave + radial vignette.
3. **Animatic** (`../scripts/animatic.py`): plays the 13 finals through the edit-sheet cut grid (432 frames @ 15 fps), with per-scene motion and a synthesized percussive bed.

**File map — finals (`final/`, 720×1280 PNG)**

| File | Scene | Beat | Type on frame |
|---|---|---|---|
| `01_enigma.png` | S01 0.00–1.73 s | Sage spiral, engraved sun, jester card swings in | card: “NAPOLEON” edge + “ENIGME” ribbon |
| `02_rise.png` | S02 1.73–4.00 s | Harlequin bedroom, clock, moon, card on chain | card: “EMPEREUR” ribbon |
| `03_price.png` | S03 4.00–7.27 s | EMPIRE booth, 1 FRANC plaque, 3 tarot cards | Rye “EMPIRE”, Cinzel “1 FRANC”, EMPEROR / EXILE / WATERLOO |
| `04_past.png` | S04 7.27–9.47 s | Van Gogh frame wall | Archivo Black “BY HIS PAST” + red marker ellipse |
| `05_eyes.png` | S05 9.47–11.27 s | Oval gold frame, painted Napoleon, foreground chains | — |
| `06_believes.png` | S06 11.27–14.60 s | Night sky, waves, globe | Zilla Slab “HE STILL BELIEVES” |
| `07_desk.png` | S07 14.60–17.27 s | Desk flat-lay, death mask, newspapers, hand, card | card: red band “NO RULE” |
| `08_memory.png` | S08 17.27–18.27 s | CRT umber smile (found footage) | — |
| `09_candle.png` | S09 18.27–19.27 s | Painted dark portrait, candle, smoke | — |
| `10_island.png` | S10 19.27–21.47 s | Keyline standee vs flat city (procedural stand-in) | — |
| `11_reveal.png` | S11 21.47–23.60 s | Checker floor, lanterns, standee (procedural stand-in) | Anton “NAPOLEON” behind figure, Archivo Black “DIED OF BOREDOM” |
| `12a_flatlay.png` | S12a 23.60–26.67 s | Graph flat-lay (procedural stand-in) | “THREE REASONS”, I/B/H tiles, red marker ellipse |
| `12_yellow_endcard.png` | S12b 26.67–28.77 s | Acid-yellow end card (procedural stand-in) | “WHYHEWASMISERABLE” / “• COM” |

**Other deliverables**

| File | What |
|---|---|
| `WHY_WAS_NAPOLEON_MISERABLE_animatic.mp4` | 432 frames · 15 fps · 28.80 s · 720×1280 · h264 + AAC stereo · ~13.8 MB |
| `animatic_audio.wav` | synthesized bed alone (44.1 kHz stereo, −16.2 dBFS RMS) |
| `animatic_contact_sheet.jpg` | every 18th frame (24 tiles) |
| `CONTACT_SHEET_final_frames.png/.jpg` | all 13 finals with captions |
| `raw/` | generated plates (10 present) |

**Bible compliance (measured)**

| Rule | Result |
|---|---|
| Cut grid | 12 cuts at 1.73 / 4.00 / 7.27 / 9.47 / 11.27 / 14.60 / 17.27 / 18.27 / 19.27 / 21.47 / 23.60 / 26.67 s — identical to reference |
| Finish stack | halftone 2.7 px @ −33°, weave, vignette on all 13 |
| Type faces | Anton / Archivo Black / Zilla Slab Bold / Cinzel / Rye |
| Marker | `#C2303E`, 7 px, 1.3-turn overshoot loop |
| Type-on / pop / whip / slide | ≈1.3 letters/frame; 115 % for 2–3 f; 2–4 f whips on 4 cuts; 60 px/frame slide on `• COM` |
| Audio | −16.2 dBFS RMS, 146 BPM bed, cut transients, memory dip, no voice |

**Known gaps**
- S10/S11/S12a/S12b currently use procedural stand-ins; the generated plates will be dropped in next pass and the animatic rebuilt.
- S12b `WHYHEWASMISERABLE` is one fitted line; S12b corner colour is approximate until the generated plate lands.
- Audio is a synthesized temp bed (no licensed music); the edit sheet allows a temp bed.
- S01/S02 card art is procedural (jester figure), consistent with the Bible palette but not hand-ink identical to the reference's engraving style.

**Regenerate:** `python3 phase2/scripts/compose_finals.py` → `python3 phase2/scripts/make_final_sheet.py` → `python3 phase2/scripts/animatic.py`.
