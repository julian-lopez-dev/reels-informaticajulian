"""Motor de los Reels de informaticajulian.com. Lee GUIA.md antes de usarlo."""
import skia, numpy as np, json, math, sys, subprocess, random, os, pathlib, multiprocessing as mp, soundfile as sf
AQUI=pathlib.Path(__file__).resolve().parent
FUENTE=str(AQUI/"Poppins-Bold.ttf")
W,H,FPS=1080,1920,30
T={};D={};CH=[];ENV=np.zeros(1);DUR=0.;VOZ=np.zeros(1);ESC=[];FX=[]
C=lambda h,a=255:skia.Color(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16),int(a))
INK="#1B1D2B"; WH="#FFFFFF"
TF=skia.Typeface.MakeFromFile(FUENTE)
clamp=lambda x:max(0.,min(1.,x)); P=lambda t,a,d:clamp((t-a)/d)
out=lambda p:1-(1-p)**3; io=lambda p:p*p*(3-2*p)
def el(p): return 0 if p<=0 else 1 if p>=1 else 1+2**(-9*p)*math.sin((p*9-.75)*2.094)
lerp=lambda a,b,p:a+(b-a)*p
fl=lambda h,a=255:skia.Paint(AntiAlias=True,Color=C(h,a))
st=lambda h,w,a=255:skia.Paint(AntiAlias=True,Color=C(h,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def both(c,path,f,w=11): c.drawPath(path,fl(f)); c.drawPath(path,st(INK,w))
def rrp(x,y,w,h,r): return skia.Path().addRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r)
def oval(x,y,rx,ry): return skia.Path().addOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry))
def line(c,pts,h,w):
    p=skia.Path(); p.moveTo(*pts[0])
    if len(pts)==3: p.quadTo(*pts[1],*pts[2])
    else:
        for q in pts[1:]: p.lineTo(*q)
    c.drawPath(p,st(h,w))
def text(c,s,x,y,size,col=WH,o=0,al=.5,oc=INK):
    f=skia.Font(TF,size); w=f.measureText(s); x-=w*al
    if o: 
        p=st(oc,o); c.drawString(s,x,y,f,p)
    c.drawString(s,x,y,f,fl(col)); return w
class at:
    def __init__(s,c,x,y,sc=1,rot=0,sy=None): s.a=(c,x,y,sc,rot,sy)
    def __enter__(s):
        c,x,y,sc,rot,sy=s.a; c.save(); c.translate(x,y); c.rotate(rot); c.scale(max(sc,.001),max(sc if sy is None else sy,.001))
    def __exit__(s,*a): s.a[0].restore()
def bg(c,a,b,t,cy=1050):
    c.clear(C(a)); 
    for i in range(12):
        p=skia.Path(); p.moveTo(540,cy)
        for k in(0,1):
            g=(i*30+k*15+t*7)*math.pi/180; p.lineTo(540+1900*math.cos(g),cy+1900*math.sin(g))
        p.close(); c.drawPath(p,fl(b))
def shadow(c,x,y,w): c.drawPath(oval(x,y,w,w*.13),fl(INK,55))
# ---------- objetos
def card(c,kind,x,y,sc=1,rot=0):
    with at(c,x,y,sc,rot):
        both(c,rrp(-105,-105,210,210,28),{"play":"#FF6B57","lol":"#FFD84D","cat":"#BDEBFF","sun":"#FFB3D1"}[kind],10)
        if kind=="play":
            both(c,oval(0,0,56,56),WH,9); p=skia.Path(); p.moveTo(-16,-28); p.lineTo(32,0); p.lineTo(-16,28); p.close(); c.drawPath(p,fl(INK))
        elif kind=="lol":
            for s in(-1,1): line(c,[(s*62,-22),(s*38,-48),(s*16,-22)],INK,11)
            m=skia.Path(); m.moveTo(-58,8); m.lineTo(58,8); m.quadTo(48,74,0,74); m.quadTo(-48,74,-58,8); m.close(); both(c,m,"#D93A4A",9)
            for s in(-1,1): both(c,oval(s*78,8,15,22),"#59C7FF",6)
        else:
            for s in(-1,1):
                p=skia.Path(); p.moveTo(s*20,-40); p.lineTo(s*62,-84); p.lineTo(s*66,-22); p.close(); both(c,p,"#FF9D4D",8)
            both(c,oval(0,-8,70,56),"#FF9D4D",8)
            for s in(-1,1):
                c.drawPath(oval(s*28,-16,9,12),fl(INK)); line(c,[(s*44,8),(s*84,0)],INK,5); line(c,[(0,4),(s*12,20),(s*24,8)],INK,6)
            text(c,"¡Buenos días!",0,88,27,WH,9)
def abuela(c,x,y,sc=1,rot=0):
    with at(c,x,y,sc,rot):
        both(c,rrp(-130,-150,260,300,16),"#C98A3C",11); both(c,rrp(-100,-120,200,240,8),"#FFF3D9",7)
        c.save(); c.clipPath(rrp(-97,-117,194,234,6),True)
        both(c,oval(0,132,86,62),"#A66BD4",8); both(c,oval(0,-84,36,30),"#D9DCE6",7); both(c,oval(0,-14,76,74),"#D9DCE6",8); both(c,oval(0,6,58,62),"#FFD2B0",8)
        for s in(-1,1):
            c.drawPath(oval(s*26,-2,22,20),fl(WH,150)); c.drawPath(oval(s*26,-2,22,20),st(INK,6)); c.drawPath(oval(s*26,0,6,8),fl(INK)); c.drawPath(oval(s*38,30,11,8),fl("#FF8F8F"))
        line(c,[(-6,-4),(6,-4)],INK,6); line(c,[(-20,34),(0,54),(20,34)],INK,7); c.restore()
def trash(c,x,y,op,t,sc=1,sq=0,mood="ok"):
    with at(c,x,y,sc*(1+sq),0,sc*(1-sq)):
        shadow(c,0,215,190)
        c.drawPath(oval(0,-150,142,34),fl(INK))
        p=skia.Path(); p.moveTo(-150,-150); p.lineTo(150,-150); p.lineTo(118,210); p.lineTo(-118,210); p.close()
        both(c,p,"#8E9BB3",12); c.drawPath(oval(0,-150,138,30),fl("#5A2030" if op>.05 else "#8E9BB3"))
        for i in(-1,0,1): line(c,[(i*62,70),(i*54,180)],"#6D7A93",13)
        for s in(-1,1):
            both(c,oval(s*48,-50,36,40),WH,9); c.drawPath(oval(s*48+(-14),-62+20*(mood=="lleno"),15,17),fl(INK))
        line(c,[(-34,22),(0,48 if mood=="ok" else 22),(34,22)],INK,10)
        c.save(); c.translate(150,-160); c.rotate(op*62); both(c,rrp(-325,-34,350,46,20),"#A9B5CB",12); both(c,rrp(-190,-66,80,34,14),"#A9B5CB",10); c.restore()
def body(fat,k=1.):
    w,h,r=185*k,300*(k if k==1 else .925),58*k; g=fat*370; p=skia.Path(); c1=lerp(h*.75,-h*.05,min(fat*1.6,1)); m=w*.72
    p.moveTo(-w+r,-h); p.lineTo(w-r,-h); p.quadTo(w,-h,w,-h+r); p.cubicTo(w,c1,w+g,h,m,h); p.lineTo(-m,h); p.cubicTo(-w-g,h,-w,c1,-w,-h+r); p.quadTo(-w,-h,-w+r,-h); p.close(); return p
def navbar(c,x,y,g,k=1,col=INK,w=6):
    line(c,[(x-g+11*k,y-13*k),(x-g-11*k,y),(x-g+11*k,y+13*k),(x-g+11*k,y-13*k)],col,w); c.drawPath(oval(x,y,13*k,13*k),st(col,w)); c.drawPath(rrp(x+g-12*k,y-12*k,24*k,24*k,4*k),st(col,w))
def phone(c,x,y,fat=0,mood="feliz",t=0,sc=1,rot=0,sq=0,look=(0,0),arms=None,hat=0,blink=True,cape=0):
    f=fat; shadow(c,x,y+405*sc,(170+f*150)*sc)
    with at(c,x,y,sc*(1+sq),rot,sc*(1-sq)):
        if cape:
            p=skia.Path(); p.moveTo(-150,-240); w=math.sin(t*14)*26; p.cubicTo(-330,-120+w,-430,120-w,-560,210+w); p.quadTo(-420,300-w,-300,290+w); p.quadTo(-160,300,150,250); p.lineTo(150,-240); p.close(); both(c,p,"#E5304A",12); line(c,[(-190,-120),(-300,60+w),(-400,190)],"#A81E35",10)
        for s in(-1,1): line(c,[(s*80,280),(s*84,370)],INK,26); both(c,oval(s*98,384,52,26),"#FF5A5F",10)
        e=185+f*195*.78; A=arms or ((-e-70,120),(e+70,120))
        for s,h in zip((-1,1),A):
            q=[(s*(185+f*95),-10),((s*(185+f*95)+h[0])/2+s*46,(h[1]-10)/2+34),h]; line(c,q,INK,26); 
        both(c,body(f),"#3A4163",13)
        sick=mood in("malo","revienta"); scn=body(f*.96,.86); c.drawPath(scn,fl("#C9F2B0" if sick else "#E9F4FF"))
        c.save(); c.clipPath(scn,True)
        if f>.08:
            R=random.Random(3)
            for i in range(int(4+f*15)):
                w=.35+f*.6; xx=R.uniform(-1,1)*(90+f*175); yy=265-R.random()*(40+f*150)
                card(c,["cat","lol","play"][i%3],xx,yy+5*math.sin(t*5+i),.42,R.uniform(-28,28))
        c.drawRect(skia.Rect.MakeXYWH(-420,226,840,70),fl(WH,235)); navbar(c,0,252,66+30*f,.95); c.restore(); c.drawPath(scn,st(INK,8)); c.drawPath(oval(0,-252,12,12),fl(INK)); c.drawPath(oval(3,-255,4,4),fl("#59C7FF"))
        # cara
        bl=blink and (t%2.7)<.11; big=mood in("susto","revienta")
        for s in(-1,1):
            ex,ey=s*70,-120; rx,ry=(52,60) if big else (45,52)
            if mood=="fiesta" or bl: line(c,[(ex-36,ey+10),(ex,ey-34),(ex+36,ey+10)] if mood=="fiesta" else [(ex-34,ey),(ex+34,ey)],INK,13); 
            else:
                both(c,oval(ex,ey,rx,ry),WH,10); pr=13 if big else 21; c.drawPath(oval(ex+look[0]*20,ey+look[1]*24,pr,pr*1.15),fl(INK))
                if mood=="malo":
                    c.save(); c.clipPath(oval(ex,ey,rx,ry),True); c.drawRect(skia.Rect.MakeLTRB(ex-60,ey-70,ex+60,ey-8),fl("#9BD37C")); c.restore(); line(c,[(ex-rx,ey-8),(ex+rx,ey-8)],INK,10); c.drawPath(oval(ex,ey,rx,ry),st(INK,10))
            if mood in("malo","susto","revienta","miedo"): line(c,[(s*36,-206),(s*108,-186)],INK,13)
            if mood in("feliz","fiesta"): c.drawPath(oval(s*112,-52,24,15),fl("#FF9FB0"))
        if mood=="feliz": line(c,[(-46,-44),(0,4),(46,-44)],INK,13)
        elif mood=="fiesta":
            m=skia.Path(); m.moveTo(-60,-52); m.lineTo(60,-52); m.quadTo(50,28,0,28); m.quadTo(-50,28,-60,-52); m.close(); both(c,m,"#D93A4A",11); c.drawPath(oval(0,10,26,13),fl("#FF8C9A"))
        elif mood=="susto": both(c,oval(0,-22,30,38+4*math.sin(t*30)),"#7A1F33",11)
        elif mood=="malo":
            p=skia.Path(); p.moveTo(-54,-26)
            for i in range(1,7): p.lineTo(-54+i*18,-26+(12 if i%2 else -12))
            c.drawPath(p,st(INK,12))
        elif mood=="revienta":
            both(c,rrp(-64,-48,128,48,18),WH,11)
            for i in(-1,0,1): line(c,[(i*32,-46),(i*32,-2)],INK,7)
            line(c,[(-60,-24),(60,-24)],INK,7)
        elif mood=="miedo": line(c,[(-34,-16),(0,-44),(34,-16)],INK,13)
        if mood in("malo","revienta","susto","miedo"):
            for i in range(3):
                q=(t*1.3+i/3)%1; s=[-1,1,1][i]; dx=s*(200+30*i*.5+q*50); dy=-230+q*170-60*math.sin(q*3.1)
                p=skia.Path(); p.moveTo(dx,dy-26); p.quadTo(dx+24,dy+12,dx,dy+18); p.quadTo(dx-24,dy+12,dx,dy-26); c.drawPath(p,fl("#59C7FF",255*(1-q))); c.drawPath(p,st(INK,6,255*(1-q)))
        for s,h in zip((-1,1),A): both(c,oval(h[0],h[1],32,32),WH,10)
        if hat:
            c.save(); c.translate(30,-300); c.rotate(10); p=skia.Path(); p.moveTo(-82,0); p.lineTo(0,-185*hat); p.lineTo(82,0); p.close(); both(c,p,"#FF4F8B",11)
            c.clipPath(p,True)
            for i in range(3): line(c,[(-90,-20-i*62),(90,-60-i*62)],"#FFD84D",15)
            c.restore()
            with at(c,62,-300-178*hat): both(c,oval(0,0,24,24),"#FFD84D",9)
# ---------- escenarios
def rect(c,x,y,w,h,col): c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),fl(col))
def poly(pts):
    p=skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); return p
def salon(c,t):
    c.clear(C("#F2D3A8")); 
    for i in range(0,W,120): rect(c,i,0,60,1330,"#EFCB9B")
    both(c,rrp(70,560,330,400,14),"#FFFFFF",9); c.save(); c.clipRect(skia.Rect.MakeXYWH(95,585,280,350)); c.clear(C("#2B3A6B")); c.drawPath(oval(300,660,34,34),fl("#FFF3C4"))
    for i in range(22): c.drawPath(oval(95+(i*67+14*math.sin(t+i))%280,585+(i*97+t*70)%350,5,5),fl(WH))
    rect(c,95,905,280,30,WH); c.restore(); rect(c,228,585,14,350,WH); rect(c,95,750,280,14,WH); both(c,rrp(50,945,370,34,8),"#FFFFFF",9)
    rect(c,0,1330,W,590,"#B9794A"); rect(c,0,1300,W,40,"#FFF7EA"); rect(c,0,1336,W,7,INK); rect(c,0,1296,W,6,INK)
    for i in range(4): rect(c,0,1430+i*130,W,6,"#A0653A"); [rect(c,(i*230+k*430)%W,1430+i*130,6,130,"#A0653A") for k in range(3)]
    c.drawPath(oval(540,1535,500,105),fl("#C94F4F")); c.drawPath(oval(540,1535,430,82),st("#F2D3A8",10))
    # arbol
    both(c,rrp(905,1270,56,100,6),"#7A4A2A",9); both(c,poly([(845,1350),(1020,1350),(1000,1450),(865,1450)]),"#D9534F",9)
    for y,w in((1280,215),(1110,175),(950,130)): both(c,poly([(933-w,y),(933,y-260),(933+w,y)]),"#2F8F5B",10)
    for i in range(11):
        yy=[1255,1240,1255,1262,1250,1085,1080,1085,930,925,1160][i]; xx=[770,850,930,1010,1075,820,933,1040,870,985,933][i]; on=(int(t*3)+i)%3
        c.drawPath(oval(xx,yy,14,14),fl(["#FFD84D","#FF6B57","#8FD8FF"][on])); c.drawPath(oval(xx,yy,14,14),st(INK,5))
    with at(c,933,690,1,8*math.sin(t*2)): both(c,poly([(0,-52),(14,-16),(52,-14),(22,10),(32,48),(0,26),(-32,48),(-22,10),(-52,-14),(-14,-16)]),"#FFD84D",8)
    # guirnalda
    line(c,[(0,150),(540,260),(1080,150)],INK,6)
    for i in range(11): u=(i+.5)/11; c.drawPath(oval(1080*u,150+220*u*(1-u)+16,13,18),fl(["#FFD84D","#FF6B57","#7ED3A0"][(i+int(t*2.5))%3]))
def cocina(c,t):
    c.clear(C("#DCEBE4"))
    for y in range(0,1330,110):
        for x in range(0,W+1,110): c.drawPath(rrp(x+4,y+4,102,102,8),fl("#E8F3EE" if (x//110+y//110)%5 else "#BFDDD0"))
    both(c,rrp(-30,560,350,790,26),"#F7F7F2",11); line(c,[(0,840),(318,840)],INK,9); line(c,[(270,690),(270,790)],"#8E9BB3",16); line(c,[(270,890),(270,1040)],"#8E9BB3",16)
    with at(c,150,700,.55,-5): card(c,"cat",0,0)
    with at(c,120,960,.42,6): abuela(c,0,0)
    both(c,rrp(400,560,620,210,14),"#D98E5B",11); line(c,[(710,565),(710,768)],INK,9)
    for x in(675,745): c.drawPath(oval(x,730,11,11),fl(INK))
    both(c,rrp(330,1060,800,46,8),"#8C6A56",10); both(c,rrp(350,1106,760,240,4),"#D98E5B",10); line(c,[(600,1110),(600,1340)],INK,8); line(c,[(850,1110),(850,1340)],INK,8)
    both(c,rrp(960,950,90,108,14),"#FF6B57",9); both(c,oval(480,1010,58,48),"#8E9BB3",9); line(c,[(425,985),(480,940),(535,985)],INK,9)
    rect(c,0,1340,W,580,"#C9B79C"); rect(c,0,1336,W,8,INK)
    for i in range(6):
        for j in range(8):
            if (i+j)%2: c.drawPath(poly([(j*150-60-i*8,1344+i*100),(j*150+90-i*8,1344+i*100),(j*150+82-i*8,1444+i*100),(j*150-68-i*8,1444+i*100)]),fl("#BBA88B"))
def sala(c,t):
    c.clear(C("#5E6B7D"))
    for i in range(6): rect(c,i*200-10,0,8,1340,"#505C6D"); [c.drawPath(oval(i*200+14,y,7,7),fl("#46515F")) for y in range(80,1320,180)]
    for x in range(-60,W,120): c.drawPath(poly([(x,1262),(x+60,1262),(x+120,1340),(x+60,1340)]),fl(INK))
    c.save(); c.clipRect(skia.Rect.MakeXYWH(0,1262,W,78)); rect(c,0,1262,W,78,"#FFC83D")
    for x in range(-120,W,120): c.drawPath(poly([(x,1262),(x+60,1262),(x+120,1340),(x+60,1340)]),fl(INK))
    c.restore(); rect(c,0,1340,W,580,"#3F4957"); rect(c,0,1336,W,8,INK)
    a=.5+.5*math.sin(t*9); both(c,rrp(480,520,120,50,10),"#2D3440",8); both(c,oval(540,500,46,52),"#FF3B4E" if a>.5 else "#8E1C2B",9)
def noche(c,t,m):
    c.clear(C("#1C1A44")); 
    for i in range(40): c.drawPath(oval((i*271)%W,(i*173)%1150,3+i%3,3+i%3),fl("#FFF3C4",120+100*math.sin(t*2+i)))
    if t>m:
        for i in range(9):
            q=((t-m)*.75+i*.37)%1; x,y=[(170,520),(900,480),(540,300),(200,880),(930,860)][i%5]
            for k in range(14):
                g=k*.4488+i; r=230*out(q); c.drawPath(oval(x+r*math.cos(g),y+r*math.sin(g)+70*q*q,11*(1-q)+2,11*(1-q)+2),fl(["#FFD84D","#FF6B9A","#7FE0FF","#9BE08A"][i%4],255*(1-q)))
    # torre del reloj
    both(c,poly([(350,640),(540,470),(730,640)]),"#7C3F3A",11); both(c,rrp(370,640,340,760,4),"#D9B58A",11); both(c,rrp(340,1040,400,40,6),"#C29A6C",9)
    line(c,[(540,470),(540,400)],INK,12); both(c,oval(540,392,20,20),"#FFD84D",7)
    for x,w,h in((-40,190,430),(130,200,300),(730,190,340),(900,220,470)):
        both(c,rrp(x,1400-h,w,h+40,4),"#37346B",9)
        for i in range(2):
            for j in range(int(h/100)): both(c,rrp(x+28+i*78,1400-h+34+j*92,44,52,4),"#FFD98A" if (i*3+j+x)%4 else "#26244F",6)
    rect(c,0,1400,W,520,"#8A5A48"); rect(c,0,1396,W,9,INK)
    for i in range(5):
        for j in range(8): c.drawPath(st_path((j*150+(i%2)*75-75,1405+i*104,150,104)),st("#754A3A",6))
    fz=P(t,m-1.6,1.6); d=oval(540,840,150,150); both(c,d,"#FFF7E2",13)
    for i in range(12): g=i*math.pi/6; line(c,[(540+122*math.cos(g),840+122*math.sin(g)),(540+136*math.cos(g),840+136*math.sin(g))],INK,9)
    g=-math.pi/2-(1-fz)*.42; line(c,[(540,840),(540+108*math.cos(g),840+108*math.sin(g))],INK,11); g=-math.pi/2-(1-fz)*.035; line(c,[(540,840),(540+68*math.cos(g),840+68*math.sin(g))],INK,17); c.drawPath(oval(540,840,13,13),fl("#D93A4A"))
def st_path(r): return skia.Path().addRect(skia.Rect.MakeXYWH(*r))
KK=["play","lol","cat"]
def consulta(c,t):
    c.clear(C("#8FB8A8"))
    for i in range(0,W,135): rect(c,i,980,6,350,"#6F9A8A")
    rect(c,0,970,W,16,"#F7EFD9"); rect(c,0,1330,W,590,"#A8724A"); rect(c,0,1300,W,38,"#F7EFD9"); rect(c,0,1336,W,7,INK)
    for i in range(4): rect(c,0,1430+i*130,W,6,"#92603C"); [rect(c,(i*210+k*420)%W,1430+i*130,6,130,"#92603C") for k in range(3)]
    c.drawPath(oval(540,1560,520,120),fl("#D9B25F")); c.drawPath(oval(540,1560,440,94),st("#B4552F",12))
    both(c,rrp(90,560,300,215,8),"#C98A3C",10); both(c,rrp(114,584,252,167,4),"#FFF8E6",6); text(c,"Título de",240,640,32,INK); text(c,"Paciencia",240,682,40,"#B4552F"); line(c,[(170,715),(200,700),(225,720),(260,702),(300,716)],INK,5)
    both(c,rrp(700,540,300,400,8),"#9A6238",10)
    for j in range(3):
        rect(c,712,650+j*128,276,12,INK)
        for k in range(7):
            if (j,k)!=(1,5): h=70+((k*37+j*23)%28); both(c,rrp(722+k*37,650+j*128-h,30,h,3),["#D9534F","#FFD84D","#4B7BB5","#F7EFD9","#7E57A8"][(k+j*2)%5],5)
    both(c,poly([(500,1300),(610,1300),(595,1210),(515,1210)]),"#D9704A",9)
    for g in(-60,-30,0,30,60):
        with at(c,555,1215,1,g+2*math.sin(t*1.5+g)): both(c,skia.Path().addOval(skia.Rect.MakeLTRB(-22,-170,22,0)),"#3E8F5B",8)
def divan(c):
    for x in(110,600): line(c,[(x,1400),(x-6,1470)],"#5B3520",24)
    p=skia.Path(); p.moveTo(40,1060); p.cubicTo(-10,1060,0,1400,50,1410); p.lineTo(660,1410); p.quadTo(700,1410,700,1360); p.quadTo(700,1310,650,1310); p.lineTo(240,1310); p.cubicTo(150,1310,140,1060,40,1060); p.close(); both(c,p,"#B4552F",13)
    for x in(300,430,560): c.drawPath(oval(x,1360,9,9),fl(INK))
def boca(t): 
    i=int(t*100); return float(ENV[i]) if 0<=i<len(ENV) else 0
def terapeuta(c,x,y,t,sc=1,look=(-1,.1),ceja=0,lib=1):
    m=boca(t)
    with at(c,x,y,sc,1.2*math.sin(t*1.7)):
        both(c,rrp(-215,-190,430,470,90),"#4F6FA8",13); both(c,rrp(-235,60,90,230,40),"#5E80BD",12); both(c,rrp(145,60,90,230,40),"#5E80BD",12)
        for s in(-1,1): line(c,[(s*60,270),(s*66,350)],INK,24); both(c,oval(s*76,360,46,24),INK,2)
        p=skia.Path(); p.moveTo(-95,-150); p.quadTo(0,-180,95,-150); p.cubicTo(120,-60,175,130,165,230); p.quadTo(160,280,110,280); p.lineTo(-110,280); p.quadTo(-160,280,-165,230); p.cubicTo(-175,130,-120,-60,-95,-150); p.close(); both(c,p,"#D93A4A",13)
        both(c,rrp(-60,-190,120,46,14),"#B52A3A",10); h=skia.Path(); h.moveTo(-190,-150); h.cubicTo(-210,-240,-120,-262,0,-262); h.cubicTo(120,-262,210,-240,190,-150); h.lineTo(112,-150); h.quadTo(104,-198,0,-200); h.quadTo(-104,-198,-112,-150); h.close(); both(c,h,"#D93A4A",13)
        both(c,oval(0,170,88,88),"#FFF3D9",10)
        for i in range(10): g=i*.6283+t*.0; c.drawPath(oval(62*math.cos(g),170+62*math.sin(g),12,12),fl(INK))
        c.drawPath(oval(0,170,26,26),fl("#D93A4A"))
        bl=(t%3.4)<.12
        for s in(-1,1):
            both(c,oval(s*52,-52,46,44),WH,11)
            if bl: line(c,[(s*52-28,-50),(s*52+28,-50)],INK,10)
            else: c.drawPath(oval(s*52+look[0]*16,-50+look[1]*16,15,18),fl(INK))
            line(c,[(s*22,-116-ceja*10),(s*84,-108-ceja*22)],INK,11)
        line(c,[(-8,-56),(8,-56)],INK,9)
        if m>.12: both(c,oval(0,28,30+8*m,7+26*m),"#7A1F33",9)
        else: line(c,[(-26,26),(0,34),(26,26)],INK,10)
        if lib:
            line(c,[(-140,60),(-190,130),(-120,150)],INK,22)
            with at(c,-120,130,1,-10+2*math.sin(t*9)): both(c,rrp(-70,-60,130,110,8),"#FFD84D",9); [line(c,[(-48,-34+k*24),(38,-34+k*24)],INK,5) for k in range(3)]
            line(c,[(140,60),(170,140),(-30+8*math.sin(t*11),110+5*math.sin(t*17))],INK,22); both(c,oval(-34+8*math.sin(t*11),108+5*math.sin(t*17),26,26),WH,9)
_n=np.random.default_rng(2).normal(0,1,(H//2,W//2)); _n=np.clip(np.abs(_n)*9,0,26).astype(np.uint8); _z=np.zeros((H//2,W//2,4),np.uint8); _z[...,3]=_n; TEX=skia.Image.fromarray(_z,colorType=skia.kRGBA_8888_ColorType)

def android(c,t,dibuja,cx=540,y=470,z=.86,hora="19:30",etiqueta=True,app="#4B3A8F"):
    """Telefono Android a pantalla. dibuja(c,W2,H2) pinta la app en 820x1130 (0,0 = bajo la barra de estado)."""
    W2,H2=820,1290
    with at(c,cx-W2*z/2,y,z):
        for yy,h in((230,190),(480,110)): both(c,rrp(W2+18,yy,22,h,8),"#3A4163",9)
        both(c,rrp(-26,-28,W2+52,H2+56,84),"#23283A",14); c.save(); c.clipPath(rrp(0,0,W2,H2,60),True)
        rect(c,0,0,W2,H2,"#FBFAFF"); c.save(); c.translate(0,64); dibuja(c,W2,1134); c.restore()
        rect(c,0,0,W2,66,app); rect(c,0,0,W2,66,"#000000") if 0 else None; c.drawRect(skia.Rect.MakeWH(W2,66),fl("#000000",50)); text(c,hora,48,46,36,WH,0,0); c.drawPath(oval(W2/2,34,17,17),fl("#0B0D16")); c.drawPath(oval(W2/2+5,29,5,5),fl("#59C7FF"))
        for r in(26,16): c.drawArc(skia.Rect.MakeLTRB(W2-210-r,50-r,W2-210+r,50+r),225,90,False,st(WH,6))
        c.drawPath(oval(W2-210,47,5,5),fl(WH)); c.drawPath(poly([(W2-168,50),(W2-136,50),(W2-136,18)]),fl(WH)); c.drawPath(rrp(W2-112,20,54,28,7),st(WH,5)); rect(c,W2-107,25,34,18,WH); rect(c,W2-56,28,6,12,WH)
        rect(c,0,H2-92,W2,92,"#F1EDF9"); rect(c,0,H2-94,W2,3,"#D8D0EC"); navbar(c,W2/2,H2-46,230,1.55,"#4A4660",7); c.restore(); c.drawPath(rrp(0,0,W2,H2,60),st(INK,9))
    if etiqueta:
        with at(c,235,1375,1,-7): both(c,rrp(-150,-52,300,104,52),"#8FE07A",12); text(c,"Android",0,22,62,INK)
def cabecera(c,titulo,W2=820,col="#4B3A8F",tres_puntos=False):
    rect(c,0,0,W2,130,col); text(c,titulo,36,88,min(50,50*(W2-140)/max(1,skia.Font(TF,50).measureText(titulo))),WH,0,0)
    if tres_puntos: [c.drawPath(oval(W2-46,45+i*22,6,6),fl(WH)) for i in range(3)]
def fila(c,y,titulo,sub="",activa=False,W2=820,interruptor=None):
    if activa: rect(c,0,y,W2,128,"#FFE98A")
    text(c,titulo,44,y+(58 if sub else 78),min(40,40*(W2-190)/max(1,skia.Font(TF,40).measureText(titulo))),INK,0,0)
    if sub: text(c,sub,44,y+100,29,"#8A86A0",0,0)
    if interruptor is not None:
        x=W2-150; both(c,rrp(x,y+34,110,60,30),"#3DCB8A" if interruptor>.5 else "#D1D1D1",7); both(c,oval(x+30+50*interruptor,y+64,24,24),WH,6)
    rect(c,44,y+126,W2-44,3,"#E6E1F2")
def toque(c,x,y,t,cuando):
    r=P(t,cuando-.12,.5)
    if 0<r<1: c.drawPath(oval(x,y,30+110*r,30+110*r),fl("#4B3A8F",130*(1-r))); c.drawPath(oval(x,y,34,34),fl("#4B3A8F",200*(1-r)))
def globo(c,x,y,sc,lineas,rot=-3,pico=1,sz=44):
    w=max(skia.Font(TF,sz).measureText(l) for l in lineas)+80; h=len(lineas)*sz*1.25+50
    with at(c,x,y,sc,rot):
        c.drawPath(poly([(pico*60,h/2-12),(pico*130,h/2-12),(pico*130,h/2+58)]),fl(WH)); line(c,[(pico*58,h/2-4),(pico*130,h/2+58),(pico*132,h/2-4)],INK,10)
        both(c,rrp(-w/2,-h/2,w,h,40),WH,11); c.drawPath(poly([(pico*64,h/2-12),(pico*126,h/2-12),(pico*126,h/2+8)]),fl(WH))
        for i,l in enumerate(lineas): text(c,l,0,-h/2+25+sz*(.95+i*1.25),sz,INK)
def pildora_web(c,t,cuando,y=1490):
    q=el(P(t,cuando,.6))
    if q>0:
        with at(c,540,y,q): both(c,rrp(-440,-72,880,144,72),"#FFD84D",13); text(c,"informaticajulian.com",0,24,70,INK)

def cargar(plan):
    """plan: {"audio": ruta wav, "tramos":[{"k","ini","fin","pausa","sub":[[ini,fin,"texto | partido"]]}]}"""
    global DUR,VOZ,ENV
    p=json.loads(pathlib.Path(plan).read_text("utf-8")); base=pathlib.Path(plan).resolve().parent
    v,sr=sf.read(base/p["audio"],dtype="float64"); v=v.mean(1) if v.ndim>1 else v
    if sr!=48000: v=np.interp(np.arange(0,len(v),sr/48000),np.arange(len(v)),v)
    t=.3
    for s in p["tramos"]:
        k,a,b=s["k"],s["ini"],s["fin"]; T[k]=t; D[k]=b-a
        for x,y,tx in s["sub"]:
            ps=[q.strip() for q in tx.split("|")]; ww=[len(q)+2 for q in ps]; u=t+x-a
            for q,w in zip(ps,ww): d=(y-x)*w/sum(ww); CH.append([u,u+d,q]); u+=d
        t+=b-a+s["pausa"]
    DUR=round(t*FPS)/FPS; VOZ=np.zeros(int((DUR+1)*48000))
    for s in p["tramos"]:
        x=v[int(s["ini"]*48000):int(s["fin"]*48000)].copy(); n=480; x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); i=int(T[s["k"]]*48000); VOZ[i:i+len(x)]+=x
    e=np.array([np.sqrt(np.mean(VOZ[i:i+1440]**2)) for i in range(0,len(VOZ)-1440,480)]); ENV=np.convolve(np.clip(e/np.percentile(e[e>.01],90),0,1.1),np.ones(4)/4,"same")
    for i in range(len(CH)): CH[i][1]=min(CH[i][1]+.45,CH[i+1][0]) if i+1<len(CH) else DUR
def caption(c,t):
    for i,(a,b,s) in enumerate(CH):
        if a<=t<b:
            p=el(P(t,a-.02,.3)); sz=min(106,106*960/skia.Font(TF,106).measureText(s))
            with at(c,540,345,.8+.2*p,-1.5): text(c,s,0,0,sz,WH,34); text(c,s,0,0,sz,"#FFE14D" if i else WH)
def frame(t):
    z=skia.Surface(W,H); c=z.getCanvas(); i=max([j for j,(a,f) in enumerate(ESC) if t>=a],default=0); a,f=ESC[i]; c.save()
    if i and t-a<.22: k=1+.12*(1-(t-a)/.22)**2; c.translate(540,960); c.scale(k,k); c.translate(-540,-960)
    f(c,t); c.restore(); c.drawImageRect(TEX,skia.Rect.MakeWH(W,H)); caption(c,t); return z.toarray(colorType=skia.kRGBA_8888_ColorType)

def sonido(salida="mix.wav"):
    """FX: lista de (nombre, segundo, volumen 0-1). Nombres: pop boing whoosh ding gulp buzz foto golpe tic click risa_no"""
    sr=48000; N=int(DUR*sr)+sr; fx=np.zeros(N); mu=np.zeros(N); R=np.random.default_rng(1)
    def add(b,x,a,g=1.): i=max(0,int(a*sr)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
    tt=lambda d:np.arange(int(d*sr))/sr
    def sw(f0,f1,d,dec): q=tt(d); return np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(q/d))/sr)*np.exp(-q*dec)*np.minimum(1,q*400)
    def noise(d,lo,hi,env): n=int(d*sr); X=np.fft.rfft(R.normal(size=n)); f=np.fft.rfftfreq(n,1/sr); X[(f<lo)|(f>hi)]=0; x=np.fft.irfft(X,n); return x/abs(x).max()*env(np.arange(n)/n)
    B=dict(pop=lambda:sw(270,900,.09,28),boing=lambda:sw(170,420,.45,7)*(1+.6*np.sin(2*np.pi*19*tt(.45))),whoosh=lambda:noise(.35,500,5000,lambda p:np.sin(np.pi*p)**2),
        ding=lambda:sum(np.sin(2*np.pi*1320*m*tt(.9))*np.exp(-tt(.9)*(5+m*2))/m for m in(1,2.76,5.4)),gulp=lambda:sw(420,110,.16,12),buzz=lambda:np.sign(np.sin(2*np.pi*150*tt(.35)))*.4*np.exp(-tt(.35)*3),
        foto=lambda:noise(.09,1500,9000,lambda p:(1-p)**2),golpe=lambda:noise(.3,60,900,lambda p:(1-p)**3),tic=lambda:noise(.03,2000,6000,lambda p:(1-p)**3),click=lambda:sw(1500,700,.03,60))
    for n,a,g in FX: add(fx,B[n](),a,g)
    for a,_ in ESC[1:]: add(fx,B["whoosh"](),a-.17,.22)
    def pluck(f,d):
        n=int(sr/f); b=R.uniform(-1,1,n); b=(b+np.roll(b,1))/2; o=np.empty(int(d*sr))
        for i in range(0,len(o),n): m=min(n,len(o)-i); o[i:i+m]=b[:m]; b=.498*(b+np.roll(b,-1))
        return o*np.minimum(1,(d-np.arange(len(o))/sr)*20)
    beat=60/104; ch=[(130.8,[523.3,659.3,784]),(110,[440,523.3,659.3]),(87.3,[440,523.3,698.5]),(98,[493.9,587.3,784])]; b=0
    while b*beat<DUR-.3:
        r,cs=ch[(b//4)%4]; a=b*beat
        if b%2==0: add(mu,pluck(r if b%4==0 else r*1.5,.45),a,.9)
        else: [add(mu,pluck(f,.22),a+j*.008,.38) for j,f in enumerate(cs)]
        add(mu,pluck(cs[(b*2)%3],.2),a+beat/2,.35); b+=1
    v=np.zeros(N); m=min(N,len(VOZ)); v[:m]=VOZ[:m]/np.sqrt(np.mean(VOZ[np.abs(VOZ)>.02]**2))*.13
    duck=1-.55*np.clip(np.convolve(np.abs(v),np.ones(6000)/6000,"same")/.04,0,1); mix=(v+fx*.34*(.6+.4*duck)+mu*.10*duck)[:int(DUR*sr)]; mix[-14400:]*=np.linspace(1,0,14400); sf.write(salida,mix/np.abs(mix).max()*.9,sr)
def _parte(a):
    i,j,o=a; p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgba","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-crf","19","-preset","veryfast","-threads","1","-vf","scale=out_color_matrix=bt709,format=yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",o],stdin=subprocess.PIPE)
    for n in range(i,j): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0
def principal(escenas,efectos,portada,salida):
    """escenas: [(segundo_inicio, funcion(c,t))]; portada: funcion(c). Uso: python X.py muestra | video"""
    from PIL import Image
    ESC[:]=escenas; FX[:]=efectos; modo=sys.argv[1] if len(sys.argv)>1 else "muestra"
    z=skia.Surface(W,H); c=z.getCanvas(); portada(c); c.drawImageRect(TEX,skia.Rect.MakeWH(W,H)); im=Image.fromarray(z.toarray(colorType=skia.kRGBA_8888_ColorType)).convert("RGB"); im.save(salida+".jpg",quality=92)
    if modo=="muestra":
        n=17; h=Image.new("RGB",(6*330,3*586),(128,)*3)
        for i in range(n): h.paste(Image.fromarray(frame((i+.6)*DUR/n)).convert("RGB").resize((324,576)),(i%6*330,i//6*586))
        h.paste(im.resize((324,576)),(5*330,2*586)); h.save("muestra.png"); print("muestra.png",round(DUR,1),"s"); return
    N=int(DUR*FPS); k=max(1,os.cpu_count() or 1); c_=[(N*i//k,N*(i+1)//k,f"_p{i}.mp4") for i in range(k)]
    with mp.get_context("fork").Pool(k) as po: po.map(_parte,c_)
    open("_l.txt","w").write("".join(f"file {x[2]}\n" for x in c_)); sonido("_mix.wav")
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i","_l.txt","-i","_mix.wav","-map","0:v","-map","1:a","-c:v","copy","-af","acompressor=threshold=-20dB:ratio=2:attack=10:release=150,loudnorm=I=-14:TP=-1.5,aresample=48000","-ac","2","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",salida+".mp4"],check=True)
    for x in c_: os.remove(x[2])
    os.remove("_l.txt"); os.remove("_mix.wav"); print(salida+".mp4",round(DUR,1),"s",os.path.getsize(salida+".mp4")//10**6,"MB")
