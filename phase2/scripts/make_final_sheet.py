#!/usr/bin/env python3
"""Rebuild phase2/final_frames/CONTACT_SHEET_final_frames.{png,jpg} from the 13 finals."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
FD=os.path.join(HERE,'fonts')
FIN=os.path.abspath(os.path.join(HERE,'..','final_frames','final'))
OUT=os.path.dirname(FIN)
FRAMES=[("01_enigma.png","S01 Enigma"),("02_rise.png","S02 Rise"),("03_price.png","S03 Price"),
        ("04_past.png","S04 Past"),("05_eyes.png","S05 Eyes"),("06_believes.png","S06 Believes"),
        ("07_desk.png","S07 Desk"),("08_memory.png","S08 Memory"),("09_candle.png","S09 Candle"),
        ("10_island.png","S10 Island"),("11_reveal.png","S11 Reveal"),("12a_flatlay.png","S12a Flat-lay"),
        ("12_yellow_endcard.png","S12b End card")]
TW,TH=320,569; PAD=20; CAP=44; COLS=4
rows=(len(FRAMES)+COLS-1)//COLS
W=COLS*TW+(COLS+1)*PAD; H=rows*(TH+CAP)+(rows+1)*PAD
sheet=Image.new('RGB',(W,H),(20,19,22)); d=ImageDraw.Draw(sheet)
fcap=ImageFont.truetype(os.path.join(FD,'ArchivoBlack-Regular.ttf'),22)
for i,(fn,cap) in enumerate(FRAMES):
    r,c=divmod(i,COLS); x=PAD+c*(TW+PAD); y=PAD+r*(TH+CAP+PAD)
    im=Image.open(os.path.join(FIN,fn)).convert('RGB').resize((TW,TH), Image.LANCZOS)
    sheet.paste(im,(x,y))
    d.text((x+TW//2,y+TH+CAP//2+2), cap, font=fcap, fill=(235,232,225), anchor='mm')
sheet.save(os.path.join(OUT,'CONTACT_SHEET_final_frames.png'))
sheet.save(os.path.join(OUT,'CONTACT_SHEET_final_frames.jpg'), quality=88)
print("sheet", sheet.size, "->", OUT)
