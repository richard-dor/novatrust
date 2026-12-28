from PIL import Image,ImageDraw,ImageFont
import math as m
from pathlib import Path
import os
fonts=Path(os.environ["INTER_FONT_DIR"])
from functools import lru_cache
@lru_cache(None)
def font(n,b):
 return ImageFont.truetype(str(fonts/('Inter_'+('700Bold' if b else '400Regular')+'.ttf')),n)
mint='#65f0c6';ice='#eff7ff';soft='#9eb5d3';blue='#80adff';red='#ff967c';gold='#f5ce77'
def label(x,y,t,n,c=ice,b=True):d.text((x,y),t,font=font(n,b),fill=c,anchor='lm')
def wire(points,t,c):
 d.line(points,fill='#31536a',width=2)
 for (x,y),(a,b) in zip(points,points[1:]):
  k=t%1;u=x+(a-x)*k;v=y+(b-y)*k
  d.ellipse((u-4,v-4,u+4,v+4),fill=c)
def frame(i,hero):
 global d
 t=i/48;im=Image.new('RGB',(1152,330 if hero else 280),'#081528');d=ImageDraw.Draw(im)
 for x in range(12,1152,24):
  for y in range(12,im.height,24):d.point((x,y),'#32516b')
 if hero:
  label(45,48,'GOVERNANCE   /   RISK MANAGEMENT   /   COMPLIANCE',17,mint)
  label(40,132,'NovaTrust',85)
  label(46,207,'Enterprise trust & assurance, engineered as code.',22,ice,False)
  label(46,281,'ORION DYNAMICS     /     GRC-AS-CODE',16,soft)
  for j,c in enumerate([blue,'#b69cff',mint]):
   y=207-j*54+round(6*m.sin(6.28*t+j));x=849
   wire([(593,y+45),(673,y+45),(742,y+9)],t*2+j/3,c)
   wire([(955,y+9),(1024,y-26),(1120,y-26)],t*2+j/3,c)
   p=[(x-126,y),(x,y+58),(x+126,y),(x,y-58)]
   d.polygon([(a,b+14) for a,b in p],fill='#132646',outline=c,width=2)
   d.polygon(p,fill=['#153770','#453574','#0b4a49'][j],outline=c,width=3)
   for r in [32,61,89]:
    d.line([(x-r,y),(x,y+r*.46),(x+r,y),(x,y-r*.46),(x-r,y)],fill=c,width=1)
   d.ellipse((841,y-8,857,y+8),fill=c)
  label(704,302,'DESIGN   /   IMPLEMENT   /   ASSURE',16,mint)
 else:
  after=i>=24
  label(32,36,'01    /    BASELINE' if not after else '02    /    RETEST',16,mint)
  label(245,36,'A01 enabled after departure' if not after else 'A01 disabled in memory',19)
  for j,(name,a,b) in enumerate([('PASS',6,7),('FAIL',3,2),('UNKNOWN',1,1)]):
   x=746+132*j;label(x,36,str(b if after else a)+'  '+name,15,[mint,red,gold][j])
  for j in range(10):
   c=red if j in (1,3) or j==0 and not after else gold if j==9 else mint
   x=32+j*110;d.rounded_rectangle((x,79,x+97,179),10,'#122740',outline=c if j==0 else '#28415b',width=2)
   label(x+15,107,'CTL%02d'%(j+1),17,soft);label(x+9,148,'UNKNOWN' if j==9 else 'FAIL' if c==red else 'PASS',14,c)
  label(32,217,'CTL02 still lacks approval.  CTL04 still fails.  CTL10 still lacks evidence.',20,ice,False)
  d.rectangle((32,252,1119,255),fill='#233751');d.rectangle((32,252,32+int(1087*t),255),fill=mint)
 return im
for name,h in [('nova',True),('retest',False)]:
 frames=[frame(i,h) for i in range(48)]
 frames[0].save(name+'.gif',save_all=True,append_images=frames[1:],duration=140,loop=0,optimize=True)
