#!/usr/bin/env python3
"""Render storyboard boards (2x2 per scene, text + beat) from the final frames."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
FD=os.path.join(HERE,'fonts')
FIN=os.path.abspath(os.path.join(HERE,'..','final_frames','final'))
BOARDS=os.path.abspath(os.path.join(HERE,'..','boards')); os.makedirs(BOARDS, exist_ok=True)
ITEMS=[("01_enigma.png","S01 ENIGMA","0.00-1.73s  jester card swings in; zoom-through out"),
       ("02_rise.png","S02 RISE","1.73-4.00s  card drops on chain into the doorway"),
       ("03_price.png","S03 PRICE","4.00-7.27s  EMPIRE booth, 1 FRANC, three tarots"),
       ("04_past.png","S04 PAST","7.27-9.47s  BY HIS PAST + red marker ellipse"),
       ("05_eyes.png","S05 EYES","9.47-11.27s  oval portrait, chains; zoom in"),
       ("06_believes.png","S06 BELIEVES","11.27-14.60s  type-on HE STILL BELIEVES"),
       ("07_desk.png","S07 DESK","14.60-17.27s  mask, news, NO RULE card"),
       ("08_memory.png","S08 MEMORY","17.27-18.27s  CRT smile, 1 s"),
       ("09_candle.png","S09 CANDLE","18.27-19.27s  candle portrait, 1 s"),
       ("10_island.png","S10 ISLAND","19.27-21.47s  standee vs city"),
       ("11_reveal.png","S11 REVEAL","21.47-23.60s  giant NAPOLEON + DIED OF BOREDOM"),
       ("12a_flatlay.png","S12a ANSWER","23.60-26.67s  THREE REASONS + I/B/H tiles"),
       ("12_yellow_endcard.png","S12b END CARD","26.67-28.77s  WHYHEWASMISERABLE / COM")]
TW,TH=360,640; PAD=24; CAP=70
f=ImageFont.truetype(os.path.join(FD,'ArchivoBlack-Regular.ttf'),20)
for i,(fn,title,beat) in enumerate(ITEMS):
    b=Image.new('RGB',(TW+2*PAD, TH+CAP+2*PAD),(18,17,20)); d=ImageDraw.Draw(b)
    im=Image.open(os.path.join(FIN,fn)).convert('RGB').resize((TW,TH), Image.LANCZOS)
    b.paste(im,(PAD,PAD))
    d.text((PAD, PAD+TH+12), title, font=f, fill=(240,236,228))
    d.text((PAD, PAD+TH+38), beat, font=ImageFont.truetype(os.path.join(FD,'ArchivoBlack-Regular.ttf'),13), fill=(190,186,178))
    b.save(os.path.join(BOARDS, f'board_{i+1:02d}.jpg'), quality=86)
print("boards:", len(ITEMS))
