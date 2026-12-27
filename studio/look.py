# python look.py words.json   puts the words on the pictures like the widget does and writes out/look.png, to be looked at
# words.json: [{"im":"name","x":"title","b":"small line","c":["#title","#small","#ground"],"ty":66 or none,"a":"say" or none}, ...]
import sys, json, os
from PIL import Image, ImageDraw, ImageFont
import glob
F=next((f for p in ('/usr/share/fonts/**/*Rounded*Bold*.ttf','/usr/share/fonts/**/DejaVuSans-Bold.ttf','/usr/share/fonts/**/*Bold*.ttf') for f in glob.glob(p,recursive=True)),None)
font=lambda z: ImageFont.truetype(F,int(z)) if F else ImageFont.load_default(z)
def wrap(d,t,f,w):
    L=[];q=''
    for x in t.split():
        n=(q+' '+x).strip()
        if q and d.textlength(n,font=f)>w: L.append(q);q=x
        else: q=n
    return L+[q]
W=json.load(open(sys.argv[1]));c=min(4,len(W));S=Image.new('RGB',(c*520,-(-len(W)//c)*544),'#222')
for i,s in enumerate(W):
    p=next(q for q in (f"out/{s['im']}.jpg",f"../w/{s['im']}.jpg",f"w/{s['im']}.jpg") if os.path.exists(q));im=Image.open(p).convert('RGB').resize((684,716));d=ImageDraw.Draw(im);n=len(s['x']);z=max(20,min(34,300/(.58*n) if n<=24 else 26))*2*.92;say=s.get('a')=='say'
    f=font(z if not say else 46);L=wrap(d,s['x'],f,604 if not say else 290);y=s.get('ty',18 if not say else 27)*2
    if say: d.rounded_rectangle((32,32,32+max(d.textlength(l,font=f) for l in L)+60,32+len(L)*54+44),44,fill='#fff')
    for l in L: d.text((342 if s.get('ty') else 40 if not say else 62,y),l,font=f,fill=s['c'][0],anchor='ma' if s.get('ty') else 'la');y+=z*1.12
    f=font(35);L=wrap(d,s.get('b',''),f,604);y=716-34-len(L)*42
    for l in L: d.text((342,y),l,font=f,fill=s['c'][1],anchor='ma');y+=42
    S.paste(im.resize((514,538)),((i%c)*520,i//c*544))
S.save('out/look.png');print('out/look.png',S.size)
