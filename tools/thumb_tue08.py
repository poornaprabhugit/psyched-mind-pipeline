from PIL import Image, ImageDraw, ImageFont, ImageFilter
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
G=(255,214,10); W,H=1280,720
def base():
    im=Image.new("RGB",(W,H),(10,10,12))
    glow=Image.new("L",(W,H),0); ImageDraw.Draw(glow).ellipse((700,40,1260,680),fill=70)
    glow=glow.filter(ImageFilter.GaussianBlur(120))
    im.paste(Image.new("RGB",(W,H),(60,48,8)),mask=glow); return im
def phone(d,cx,cy,w=230,h=440,screen=(18,18,22)):
    d.rounded_rectangle((cx-w//2,cy-h//2,cx+w//2,cy+h//2),36,fill=(30,30,34),outline=(90,90,96),width=5)
    d.rounded_rectangle((cx-w//2+16,cy-h//2+40,cx+w//2-16,cy+h//2-40),18,fill=screen)
def lock(d,cx,cy,s=1.0):
    d.arc((cx-45*s,cy-110*s,cx+45*s,cy-10*s),180,360,fill=G,width=int(18*s))
    d.line((cx-45*s,cy-60*s,cx-45*s,cy-20*s),fill=G,width=int(18*s)); d.line((cx+45*s,cy-60*s,cx+45*s,cy-20*s),fill=G,width=int(18*s))
    d.rounded_rectangle((cx-75*s,cy-30*s,cx+75*s,cy+80*s),16,fill=G)
    d.ellipse((cx-12*s,cy+5*s,cx+12*s,cy+29*s),fill=(10,10,12))
def T(d,xy,s,sz,col=G,anchor="lm"):
    f=ImageFont.truetype(FB,sz); d.text(xy,s,font=f,fill=col,anchor=anchor,stroke_width=3,stroke_fill=(0,0,0))
# A: locked phone + "IT'S NOT DOPAMINE"
im=base(); d=ImageDraw.Draw(im)
phone(d,980,370); lock(d,980,380,1.15)
T(d,(60,250),"IT'S NOT",120,(255,255,255)); T(d,(60,400),"DOPAMINE",120)
d.line((60,470,768,470),fill=G,width=8)
T(d,(60,545),"3 studies",56,(200,200,200))
im.save("/tmp/th/A.jpg",quality=92)
# B: phone with 10-min ring
im=base(); d=ImageDraw.Draw(im)
cx,cy=980,370
d.ellipse((cx-250,cy-250,cx+250,cy+250),outline=(60,52,20),width=22)
d.arc((cx-250,cy-250,cx+250,cy+250),-90,-90+60,fill=G,width=22)
phone(d,cx,cy,190,360)
T(d,(cx,cy),"10:00",64,G,"mm")
T(d,(60,250),"10 MIN",130,G); T(d,(60,400),"A DAY",130,(255,255,255))
T(d,(60,530),"the part that works",54,(200,200,200))
im.save("/tmp/th/B.jpg",quality=92)
