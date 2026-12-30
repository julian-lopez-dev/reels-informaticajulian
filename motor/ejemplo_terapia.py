import skia, numpy as np, json, math, sys, subprocess, random, os, soundfile as sf
W,H,FPS=1080,1920,30
SEG=[("R0",0,.55,.4,[(0,.5,"Respira")]),("R1",.95,1.88,.42,[(.98,1.83,"No es culpa tuya")]),("R2",2.4,3.82,.5,[(2.45,3.76,"Es del grupo | de la familia")]),
("T0",4.67,5.9,.35,[(4.72,5.85,"Ese grupo es como | el trastero")]),("T1",6.53,7.17,.2,[(6.58,7.12,"Todo entra")]),("T2",7.45,8.15,.65,[(7.5,8.09,"y nada sale")]),
("B0",8.93,11.35,.38,[(8.98,11.29,"El brindis, | grabado desde | cuatro ángulos")]),("B1",11.91,13.65,.42,[(11.96,13.59,"El mismo meme, | siete veces")]),("B2",14.14,16.02,.7,[(14.19,14.78,"Y tu primo..."),(15.06,15.95,"haciendo el trenecito")]),
("B3",17.08,19.2,.65,[(17.13,19.13,"Es normal que tu móvil | esté a punto | de reventar")]),("C0",20.28,21.62,.55,[(20.33,21.56,"Pero esto | tiene arreglo")]),
("C1",22.41,29.9,1.15,[(22.46,23.02,"En WhatsApp"),(23.46,24.45,"entra en Ajustes"),(25.0,27.07,"Luego, en | Almacenamiento | y datos"),(27.47,28.02,"Y ahí, en"),(28.32,29.84,"Administrar | almacenamiento")]),
("D0",30.4,33.75,.6,[(30.94,32.01,"Mira los que | más ocupan"),(32.89,33.68,"Mira qué pintas")]),("D1",34.56,35.61,.42,[(34.61,35.55,"Marca | los que sobran")]),("D2",36.23,36.82,.5,[(36.28,36.75,"y déjalos ir")]),("D3",37.38,38.0,1.15,[(37.43,37.93,"A la basura")]),
("E0",38.88,41.94,.75,[(38.93,39.28,"Eso sí"),(39.63,40.93,"no le des a | «Seleccionar todo»"),(41.25,41.87,"en plan valiente")]),("E1",42.57,43.82,.36,[(42.62,43.76,"Los memes | vuelven solos")]),("E2",44.11,45.52,1.0,[(44.16,45.0,"La foto | de la abuela"),(45.27,45.4,"no")]),
("F0",46.51,48.05,.42,[(46.56,47.98,"Hazlo antes de | las campanadas")]),("F1",48.44,50.27,.42,[(48.49,50.2,"Tu móvil también | quiere empezar | el año a dieta")]),("F2",51.05,53.61,1.3,[(51.1,53.54,"Más trucos en | informaticajulian.com")])]
T={};D={};CH=[];t=.3
for k,a,b,g,cs in SEG:
    T[k]=t; D[k]=b-a
    for x,y,tx in cs:
        ps=[p.strip() for p in tx.split("|")]; ww=[len(p)+2 for p in ps]; u=t+x-a
        for p,w in zip(ps,ww): d=(y-x)*w/sum(ww); CH.append([u,u+d,p]); u+=d
    t+=b-a+g
DUR=round(t*FPS)/FPS
S=dict(R=0,T=T["T0"]-.2,B=T["B0"]-.2,N=T["B3"]-.25,M=T["C1"]-.3,D=T["D0"]+.1,E=T["E0"]-.25,F=T["F0"]-.25); ORD="RTBNMDEF"
_v,_sr=sf.read("tts/hali.wav",dtype="float64"); VOZ=np.zeros(int((DUR+1)*48000))
for k,a,b,g,cs in SEG:
    x=_v[int(a*_sr):int(b*_sr)].copy(); n=480; x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); i=int(T[k]*48000); VOZ[i:i+len(x)]+=x
ENV=np.array([np.sqrt(np.mean(VOZ[i:i+1440]**2)) for i in range(0,len(VOZ)-1440,480)]); ENV=np.clip(ENV/np.percentile(ENV[ENV>.01],90),0,1.1); ENV=np.convolve(ENV,np.ones(4)/4,"same")
C=lambda h,a=255:skia.Color(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16),int(a))
INK="#1B1D2B"; WH="#FFFFFF"
TF=skia.Typeface.MakeFromFile("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf")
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
def finger(c,x,y,sc=1,rot=0,cape=0,t=0):
    with at(c,x,y,sc,rot):
        if cape:
            p=skia.Path(); p.moveTo(-60,150); f=22*math.sin(t*13); p.quadTo(120,170+f,300,120+f); p.lineTo(330,330-f); p.quadTo(120,330+f,-50,300); p.close(); both(c,p,"#E5304A",11)
        both(c,rrp(-85,90,190,210,70),"#FFC79A",11); both(c,rrp(-62,-20,92,230,46),"#FFC79A",11)
        c.drawPath(rrp(-55,110,78,100,30),fl("#FFC79A")); c.drawPath(rrp(-40,-8,48,46,22),fl("#FFE9DA"))
        for i in range(3): line(c,[(40+i*2,150+i*42),(100,150+i*42)],INK,8)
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
# ---------- chat del grupo (interfaz inventada)
def brindis(c,w,h,v,t):
    rect(c,0,0,w,h,["#F7B267","#7FB7E6","#C79BEA","#8FD3A5"][v]); c.save(); c.translate(w/2,h*.56); c.rotate([0,-24,180,14][v]); z=[1,1.25,.95,1.7][v]*h/230; c.scale(z,z)
    k=10*abs(math.sin(t*6))
    for s in(-1,1):
        c.save(); c.translate(s*(34+k),0); c.rotate(s*-14); both(c,poly([(-20,-70),(20,-70),(10,6),(-10,6)]),"#FFF6CF",6); c.drawPath(poly([(-16,-44),(16,-44),(9,3),(-9,3)]),fl("#FFD23F")); line(c,[(0,6),(0,48)],INK,7); line(c,[(-20,50),(20,50)],INK,8); c.restore()
    c.restore()
def tren(c,w,h,t):
    rect(c,0,0,w,h,"#5B4B9A"); rect(c,0,h*.78,w,h*.22,"#3F3373")
    for i in range(10): c.drawPath(oval(i*w/9,24+(i%2)*14,10,10),fl(["#FFD84D","#FF6B9A","#7FE0FF"][(i+int(t*5))%3]))
    for i in range(5):
        x=((i*.2+t*.16)%1.15-.07)*w; b=abs(math.sin(t*9+i*1.2))*20; y=h*.78-b; col=["#FF6B57","#FFD84D","#3DCB8A","#59C7FF","#FF9FD0"][i]
        for s in(-1,1): line(c,[(x+s*13,y-34),(x+s*18+10*math.sin(t*9+i),y+12)],INK,11)
        both(c,rrp(x-32,y-128,64,100,26),col,8); line(c,[(x+20,y-98),(x+76,y-108)],INK,11); both(c,oval(x,y-158,34,34),["#FFD2B0","#E8B48C","#FFD2B0","#C98F68","#FFD2B0"][i],8)
        if i==4 or i==1: both(c,poly([(x-28,y-184),(x+28,y-184),(x+4,y-240)]),"#E5304A",7)
        c.drawPath(oval(x+10,y-164,4,6),fl(INK)); line(c,[(x-2,y-148),(x+9,y-140),(x+20,y-148)],INK,5)
MSG=[(T["B0"]+i*.36,"Cuñado Paco","#C2410C",330,("b",i)) for i in range(4)]+[(T["B1"]+i*.2,"Tía Loli","#7C3AED",250,("m",i)) for i in range(7)]+[(T["B2"]+.05,"Primo Dani","#0F766E",560,("t",0))]
def chat(c,t):
    c.clear(C("#E9E4F5"))
    for i in range(60): 
        with at(c,(i*173)%W,(i*241)%H,.8,i*40): line(c,[(-14,0),(14,0)],"#D8D0EC",7); line(c,[(0,-14),(0,14)],"#D8D0EC",7)
    tot=sum((m[3]+34)*out(P(t,m[0],.2)) for m in MSG); y=1640-tot
    for a,n,col,h,(k,i) in MSG:
        p=el(P(t,a,.4)); 
        if t<a: break
        if y+h>380:
            w={"b":560,"m":300,"t":860}[k]
            with at(c,60,y+h,p):
                c.translate(0,-h); both(c,rrp(0,0,w,h,30),WH,8); text(c,n,26,48,36,col,0,0); c.save(); c.clipPath(rrp(18,66,w-36,h-84,18),True); c.translate(18,66)
                iw,ih=w-36,h-84
                if k=="b": brindis(c,iw,ih,i,t)
                elif k=="t": tren(c,iw,ih,t)
                else: rect(c,0,0,iw,ih,"#FFF0B3"); card(c,"lol",iw/2,ih/2,.72,(-1)**i*5)
                c.restore()
                if k!="m":
                    cx,cy=(w-90,96) if k=="t" else (w/2,66+ih/2)
                    if k=="b": c.drawPath(oval(cx,cy,40,40),fl(INK,170)); c.drawPath(poly([(cx-12,cy-20),(cx+20,cy),(cx-12,cy+20)]),fl(WH))
                    text(c,["0:48","0:51","1:12","0:47"][i] if k=="b" else "3:26",w-36,h-32,32,WH,8,1)
                if k=="m" and i: both(c,oval(w,h-30,40,40),"#FF3B4E",7); text(c,f"x{i+1}",w,h-17,34)
        y+=(h+34)*out(P(t,a,.2))
    rect(c,0,0,W,520,"#4B3A8F"); rect(c,0,516,W,9,INK); 
    both(c,oval(110,448,46,46),"#FFD84D",7)
    for q,z in((-20,16),(20,16),(0,20)): c.drawPath(oval(110+q,440+(q==0)*4,z*.7,z*.7),fl(INK)); c.drawPath(oval(110+q,470,z,z*.8),fl(INK))
    text(c,"La familia",180,445,50,WH,0,0); text(c,"Tía Loli está escribiendo…",180,490,31,"#CFC4F5",0,0)
    rect(c,0,1690,W,230,"#DCD5EE"); both(c,rrp(50,1712,820,96,48),WH,8); both(c,oval(960,1760,48,48),"#4B3A8F",8); c.drawPath(poly([(942,1736),(988,1760),(942,1784)]),fl(WH)); rect(c,0,1836,W,84,"#F1EDF9"); navbar(c,540,1878,280,1.6,"#4A4660",7)
# ---------- escenas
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
def sR(c,t):
    consulta(c,t); divan(c); z=.018*math.sin(t*2.2)
    mood="malo" if t<T["R1"]+.4 else "miedo"
    phone(c,370,1160,.85+.04*math.sin(t*2.4),mood,t,.66,-68,z,look=(.7,-.3),arms=((-300,-70),(330,60)))
    terapeuta(c,850,1140,t,.92,look=(-1,.2))
    if t<T["R1"]:   # respira
        q=P(t,T["R0"]+.2,.9)
        for i in range(3): c.drawPath(oval(190-60*q-i*36,960-120*q-i*46,(18+i*9)*(.6+q),(14+i*7)*(.6+q)),fl(WH,190*(1-q)))
    if t>T["R2"]:
        p=el(P(t,T["R2"]+.35,.45))
        with at(c,560,880,p,-3): both(c,rrp(-230,-120,460,200,44),WH,11); c.drawPath(poly([(120,70),(200,70),(190,130)]),fl(WH)); line(c,[(118,78),(190,132),(200,74)],INK,10); [card(c,KK[i%3],-140+i*140,-20+8*math.sin(t*7+i),.62,6*(-1)**i) for i in range(3)]
IN=[T["T0"]+.35+i*.17 for i in range(15) if T["T0"]+.35+i*.17<T["T2"]-.1]; SLAM=T["T2"]+.02
def sT(c,t):
    c.clear(C("#D8C3A5")); 
    for i in range(0,W,90): rect(c,i,0,44,1350,"#D2BB9A")
    rect(c,0,1350,W,570,"#8A6A4F"); rect(c,0,1346,W,8,INK)
    for i in range(4): rect(c,0,1450+i*120,W,6,"#765940")
    k=clamp((t-T["T0"])/(SLAM-T["T0"])); n=sum(t>=x+.3 for x in IN); j=math.sin(t*60)*7*(t>SLAM)*(.4+.6*math.exp(-(t-SLAM)*1.5))
    both(c,rrp(210,560,660,800,8),"#F7EFD9",13); both(c,rrp(250,600,580,752,4),"#2A2233",10)
    c.save(); c.clipPath(rrp(255,605,570,745,4),True); R=random.Random(7)
    for i in range(min(46,6+int(n*2.8))): card(c,KK[i%3],R.uniform(290,790),1300-(i//6)*92-R.uniform(0,30),R.uniform(.72,1.0),R.uniform(-35,35))
    c.restore()
    cl=el(P(t,SLAM-.12,.35))
    if cl<=.02: both(c,poly([(830,600),(1010,540),(1010,1420),(830,1352)]),"#B9794A",12); c.drawPath(oval(985,1000,14,14),fl("#FFD84D"))
    else:
        b=46*min(1,cl)*(1+.12*math.sin(t*9)); p=skia.Path(); p.moveTo(250+j,600); p.lineTo(830+j,600); p.quadTo(830+b+j,980,830+j,1352); p.lineTo(250+j,1352); p.quadTo(250-b+j,980,250+j,600); p.close(); both(c,p,"#B9794A",13)
        for y in(660,1010): both(c,rrp(320-b*.3+j,y,440+b*.6,280,16),"#C98A5B",9)
        both(c,oval(300+j,1000,20,20),"#FFD84D",8)
        for i in range(4): card(c,KK[i%3],[262,825,836,250][i]+j,[760,720,1230,1290][i],.42,[20,-30,14,-18][i])
    both(c,rrp(370,480,340,104,14),"#4B3A8F",11); text(c,"La familia",540,548,56,WH)
    for i,x in enumerate(IN):
        p=P(t,x-.12,.42)
        if 0<p<1: s=(-1)**i; card(c,KK[i%3],lerp(540+s*760,540,p),lerp(760+90*(i%4),900,p)-150*math.sin(p*3.14),1.3-.6*p,s*p*400)
def sN(c,t):
    consulta(c,t); divan(c); ok=t>T["C0"]; q=P(t,T["B3"],D["B3"]+.2); f=(.85+.5*io(q)) if not ok else 1.35-.35*out(P(t,T["C0"],.4)); j=14*q if not ok else 0
    phone(c,370+j*math.sin(t*70),1160+j*.6*math.cos(t*61),f,"revienta" if not ok and q>.25 else "malo" if not ok else "feliz",t,.66,-68,.02*math.sin(t*8),look=(.7,-.4),arms=((-330,-90),(350,80)))
    b=io(P(t,T["B3"]+.9,.4))*(1-io(P(t,T["C0"]-.1,.3)))
    terapeuta(c,850+70*b,1140,t,.92,look=(-1,.2),ceja=1.2*b,lib=1)
    if q>.3 and not ok:
        for i in range(9): g=math.pi+i*.393; r1=370+24*math.sin(t*30+i); line(c,[(380+r1*math.cos(g),1130+r1*.8*math.sin(g)),(380+(r1+60)*math.cos(g),1130+(r1+60)*.8*math.sin(g))],"#D93A4A",14)
_c=T["C1"]-22.41
TAP=[_c+24.3,_c+26.85,_c+29.6]
def ico(c,k,x,y):
    if k==0: line(c,[(x-14,y+16),(x-14,y-10),(x,y-22),(x+14,y-10),(x+14,y+16)],INK,6)
    elif k==1: c.drawPath(oval(x,y,18,18),st(INK,6)); line(c,[(x,y-9),(x,y),(x+8,y+4)],INK,5)
    elif k==2: c.drawPath(rrp(x-18,y-20,36,40,5),st(INK,6)); line(c,[(x-17,y),(x+17,y)],INK,5)
    else: line(c,[(x-16,y-10),(x+16,y-10)],INK,6); line(c,[(x-16,y+8),(x+6,y+8)],INK,6)
def pantalla(c,n,t,W2,H2):
    rect(c,0,0,W2,H2,"#FBFAFF"); rect(c,0,0,W2,150,"#4B3A8F"); text(c,["Chats","Ajustes","Almacenamiento y datos","Administrar almacenamiento"][n],36,112,[50,50,46,42][n],WH,0,0)
    def row(y,s,sub,hot,k):
        z=TAP[n]
        if hot: rect(c,0,y,W2,128,"#FFE98A" if t>z-.5 else "#FBFAFF")
        ico(c,k%4,60,y+64); text(c,s,116,y+58 if sub else y+78,40,INK,0,0)
        if sub: text(c,sub,116,y+100,29,"#8A86A0",0,0)
        rect(c,116,y+126,W2-116,3,"#E6E1F2")
    if n==0:
        for i,(s,u) in enumerate([("La familia","Tía Loli: 7 fotos"),("Trabajo","Reunión el lunes, lo siento"),("Mamá","¿Has comido?"),("Comunidad","El ascensor, otra vez"),("Pádel","¿Quién falta?")]):
            y=170+i*150; both(c,oval(76,y+66,40,40),["#FFD84D","#7FB7E6","#FF9FB0","#8FD3A5","#F7B267"][i],6); text(c,s,146,y+58,40,INK,0,0); text(c,u,146,y+102,30,"#8A86A0",0,0)
        for i in range(3): c.drawPath(oval(W2-46,72+i*22,6,6),fl(WH))
        q=el(P(t,T["C1"]+.35,.35))
        if q>0:
            with at(c,W2-40,130,q): both(c,rrp(-400,0,400,330,20),WH,8); rect(c,-394,222,388,92,"#FFE98A"); [text(c,s,-364,76+i*100,42,INK,0,0) for i,s in enumerate(["Nuevo grupo","Destacados","Ajustes"])]
    elif n==1:
        for i,(s,u) in enumerate([("Cuenta","Seguridad y número"),("Privacidad","Quién ve qué"),("Notificaciones","Tonos y avisos"),("Almacenamiento y datos","Aquí es"),("Ayuda","Por si acaso")]): row(170+i*134,s,u,i==3,i)
    elif n==2:
        for i,(s,u) in enumerate([("Administrar almacenamiento","Aquí está el lío"),("Uso de red",""),("Descarga automática","Quita los vídeos")]): row(170+i*134,s,u,i==0,i+2)
    else:
        text(c,"Ocupado",36,230,38,INK,0,0); both(c,rrp(36,256,W2-72,50,25),"#E6E1F2",7); both(c,rrp(36,256,(W2-72)*.93*out(P(t,TAP[2]+.15,.5)),50,25),"#FF5A5F",7)
        for i,s in enumerate(["Reenviados muchas veces","De más de 5 MB"]):
            y=350+i*300; text(c,s,36,y+34,38,INK,0,0)
            for k in range(4): card(c,KK[(k+i)%3],122+k*184,y+160,.78*el(P(t,TAP[2]+.25+k*.07+i*.1,.4)))
POS=[(560,392),(330,636),(330,234)]
def sC(c,t):
    consulta(c,t); m=io(P(t,T["C1"]-.3,.35))
    if m<1: divan(c); phone(c,370,1160,1.0,"feliz",t,.66,-68,0,look=(.7,-.4)); terapeuta(c,850,1140,t,.92)
    if m:
        c.drawRect(skia.Rect.MakeWH(W,H),fl(INK,90*m)); W2,H2,z0=820,1290,.86
        with at(c,540-W2*z0/2,470+(1-m)*1500,z0):
            for y,h in((230,190),(480,110)): both(c,rrp(W2+18,y,22,h,8),"#3A4163",9)
            both(c,rrp(-26,-28,W2+52,H2+56,84),"#23283A",14); c.save(); c.clipPath(rrp(0,0,W2,H2,60),True)
            n=sum(t>=z+.16 for z in TAP); q=out(P(t,TAP[n-1]+.16,.28)) if n else 1
            c.save(); c.translate(0,64)
            if n and q<1: c.save(); c.translate(-W2*q*.4,0); pantalla(c,n-1,t,W2,H2); c.restore()
            c.save(); c.translate(W2*(1-q),0); pantalla(c,n,t,W2,H2); c.restore()
            for z,(x,y) in zip(TAP,POS):
                r=P(t,z-.12,.5)
                if 0<r<1: c.drawPath(oval(x,y,30+110*r,30+110*r),fl("#4B3A8F",130*(1-r))); c.drawPath(oval(x,y,34,34),fl("#4B3A8F",200*(1-r)))
            c.restore()
            rect(c,0,0,W2,66,"#3A2D73"); text(c,"22:30",48,46,36,WH,0,0); c.drawPath(oval(W2/2,34,17,17),fl("#0B0D16")); c.drawPath(oval(W2/2+5,29,5,5),fl("#59C7FF"))
            for r in(26,16): c.drawArc(skia.Rect.MakeLTRB(W2-210-r,50-r,W2-210+r,50+r),225,90,False,st(WH,6))
            c.drawPath(oval(W2-210,47,5,5),fl(WH)); c.drawPath(poly([(W2-168,50),(W2-136,50),(W2-136,18)]),fl(WH)); c.drawPath(rrp(W2-112,20,54,28,7),st(WH,5)); rect(c,W2-107,25,14,18,"#FF6B6B"); rect(c,W2-56,28,6,12,WH)
            rect(c,0,H2-92,W2,92,"#F1EDF9"); rect(c,0,H2-94,W2,3,"#D8D0EC"); navbar(c,W2/2,H2-46,230,1.55,"#4A4660",7)
            c.restore(); c.drawPath(rrp(0,0,W2,H2,60),st(INK,9))
        e=el(P(t,T["C1"]+.15,.45))
        if e>0:
            with at(c,235,1375,e,-7): both(c,rrp(-150,-52,300,104,52),"#8FE07A",12); text(c,"Android",0,22,62,INK)
EAT=[T["D2"]+.62+i*.2 for i in range(6)]; KD=["play","lol","cat","play","lol","cat"]
def sD(c,t):
    if t<T["D1"]-.15:
        c.clear(C("#E8DCC4"))
        for i in range(8): y=560+i*130; c.drawRect(skia.Rect.MakeXYWH(0,y,W,8),fl("#B8A888")); text(c,f"{40-i*5} MB",28,y-14,34,"#9A8A6A",0,0)
        c.drawRect(skia.Rect.MakeXYWH(0,1500,W,420),fl("#8C7B62"))
        for i,k in enumerate(["play","lol","cat"]):
            p=el(P(t,T["D0"]+.15+i*.2,.5)); s=[1.75,1.25,1.0][i]; x=[265,600,880][i]; y=1500-105*s-70+(1-p)*900; wob=4*math.sin(t*7+i*2)
            for q in(-1,1): line(c,[(x+q*42*s,y+100*s),(x+q*42*s,1498)],INK,20); both(c,oval(x+q*52*s,1502,36,17),INK,2)
            card(c,k,x,y,s,wob*.5)
            line(c,[(x-105*s,y+20),(x-112*s,y+88*s),(x-46*s,y+88*s)],INK,18); line(c,[(x+105*s,y+20),(x+112*s,y+88*s),(x+46*s,y+88*s)],INK,18)
            with at(c,x,y+88*s,1,wob): both(c,rrp(-92,-36,184,72,10),WH,9); text(c,["38 MB","24 MB","12 MB"][i],0,17,44,INK)
        for z in(T["D0"]+1.0,T["D0"]+2.55):
            q=P(t,z,.28)
            if 0<q<1: c.drawRect(skia.Rect.MakeWH(W,H),fl(WH,235*(1-q)))
        return
    cocina(c,t); f=1.0
    for e in EAT: f-=el(P(t,e-.45,.5))/6
    last=max([e for e in EAT if e<=t],default=-9); k=math.exp(-(t-last)*8)*.13; op=el(P(t,T["D1"]+.1,.5))*(1-P(t,EAT[-1]+.05,.12)); done=t>EAT[-1]+.1
    phone(c,320,1190,max(0,f)*.9,"malo" if f>.6 else "miedo" if f>.25 else "feliz" if not done else "fiesta",t,.86,3*math.sin(t*9),.02*math.sin(t*16)-(.05*abs(math.sin(t*9)) if done else 0),look=(.8,.1),arms=((-300,100),(260+f*90,-70)) if not done else ((-260,-190),(260,-190)))
    trash(c,830,1335,op,t,1.05,k,"lleno" if done else "ok")
    for i,e in enumerate(EAT):
        p=P(t,e-.5,.5)
        if 0<p<1: card(c,KD[i],lerp(330,815,p),lerp(1180,1110,p)-560*math.sin(p*3.1416)*(1-.15*p),1.05-.5*p,p*540)
    q=P(t,EAT[-1]+.3,.8)
    if 0<q<1: text(c,"¡burp!",810+30*math.sin(q*9),1030-120*q,80,WH,22)

FRE=T["E0"]+2.37; CATCH=T["E2"]+1.16
def boton(c,t):
    both(c,poly([(330,1250),(750,1250),(800,1560),(280,1560)]),"#8E9BB3",13)
    both(c,rrp(110,1100,860,170,60),"#A3122B",14); both(c,rrp(110,1060+6*math.sin(t*12),860,160,60),"#FF3B4E",14); text(c,"Seleccionar todo",540,1168+6*math.sin(t*12),86,WH)
def sE(c,t):
    if t<T["E1"]-.1:
        sala(c,t); boton(c,t); a=P(t,T["E0"]+.1,FRE-T["E0"]-.1); g=t>FRE; q=P(t,FRE,.5)
        x=lerp(-420,470,out(a)); y=lerp(760,790,a)+20*math.sin(t*6)
        if not g: phone(c,x,y,0,"fiesta",t,.62,62,0,arms=((-120,-420),(190,-60)),cape=1,blink=False)
        else: phone(c,470+10*math.sin(t*50)*(1-q),lerp(790,770,q),0,"susto",t,.62,lerp(62,-6,el(q)),.05*math.exp(-(t-FRE)*5),look=(.2,1),arms=((-290,-60+40*math.sin(t*25)),(290,-60-40*math.sin(t*25))),cape=1,blink=False)
        return
    cocina(c,t)
    if t<T["E2"]-.1:
        trash(c,540,1330,1,t,1.1,.04*math.sin(t*20))
        for i in range(12):
            p=((t-T["E1"])*1.15-i*.09)
            if 0<p<1.2: s=(-1)**i; card(c,["lol","cat","play"][i%3],540+s*(60+i*38)*p*1.2,1170-900*math.sin(min(p,1.2)*2.5)*(.7+.03*i),.6+.5*p,s*p*500)
        return
    trash(c,820,1360,1,t,.95); p=P(t,T["E2"]-.1,CATCH-T["E2"]+.1); g=t>=CATCH; dv=io(P(t,CATCH-.55,.55))
    if not g:
        phone(c,lerp(-330,430,dv),1190-120*math.sin(dv*3.1),0,"susto",t,.88,12*dv,0,look=(1,-.3),arms=((-200,-60),(300,-80)),blink=False); abuela(c,lerp(900,690,p),lerp(560,1090,p*p),1.15,30*math.sin(p*5))
    else:
        q=el(P(t,CATCH,.5)); phone(c,430,1190,0,"fiesta",t,.88+.06*q,5*math.sin(t*5),0,arms=((-120,190),(130,190))); abuela(c,430,1295,lerp(1.15,.95,q),6*math.sin(t*5))
        with at(c,430,1390,.88): both(c,oval(-125,20,32,32),WH,10); both(c,oval(130,20,32,32),WH,10)
        for i in range(5):
            r=((t-CATCH)*.7+i*.2)%1
            with at(c,430+(i-2)*150+20*math.sin(t*4+i),940-300*r,.8+.3*(i%2)):
                h=skia.Path(); h.moveTo(0,34); h.cubicTo(-70,-14,-36,-62,0,-24); h.cubicTo(36,-62,70,-14,0,34); c.drawPath(h,fl("#FF4F6D",255*(1-r)))
MID=T["F0"]+D["F0"]+.1
def sF(c,t):
    noche(c,t,MID); n=t>=MID; b=abs(math.sin((t-MID)*7)) if n else 0; e=out(P(t,T["F2"]-.2,.35))
    phone(c,540,1370-190*e-60*b,0,"fiesta" if n else "feliz",t,.68+.1*e,(9*math.sin((t-MID)*7) if n else 0),(-.05*b if n else .02*math.sin(t*9)),look=(0,-1),hat=el(P(t,S["F"]+.1,.5)),arms=((-270,-190-60*math.sin(t*13)),(270,-190+60*math.sin(t*13))) if n else None)
    q=el(P(t,T["F2"]+.35,.6))
    if q>0:
        with at(c,540,1590,q): both(c,rrp(-440,-72,880,144,72),"#FFD84D",13); text(c,"informaticajulian.com",0,24,70,INK)
SC=dict(R=sR,T=sT,B=chat,N=sN,M=sC,D=sD,E=sE,F=sF)
for i in range(len(CH)): CH[i][1]=min(CH[i][1]+.45,CH[i+1][0]) if i+1<len(CH) else DUR
def caption(c,t):
    for a,b,s in CH:
        if a<=t<b:
            if s=="informaticajulian.com": s="Más trucos en"; p=1
            else: p=el(P(t,a-.02,.3))
            sz=min(106,106*960/skia.Font(TF,106).measureText(s))
            with at(c,540,345,.8+.2*p,-1.5): text(c,s,0,0,sz,WH,34); text(c,s,0,0,sz,"#FFE14D" if a!=CH[0][0] else WH)
_n=np.random.default_rng(2).normal(0,1,(H//2,W//2)); _n=np.clip(np.abs(_n)*9,0,26).astype(np.uint8); _z=np.zeros((H//2,W//2,4),np.uint8); _z[...,3]=_n; TEX=skia.Image.fromarray(_z,colorType=skia.kRGBA_8888_ColorType)
def frame(t):
    sf_=skia.Surface(W,H); c=sf_.getCanvas(); k=[x for x in ORD if t>=S[x]][-1]; c.save()
    i=ORD.index(k)
    if i and k!="M" and t-S[k]<.22: z=1+.12*(1-(t-S[k])/.22)**2; c.translate(540,960); c.scale(z,z); c.translate(-540,-960)
    SC[k](c,t); c.restore(); c.drawImageRect(TEX,skia.Rect.MakeWH(W,H)); caption(c,t); return sf_.toarray(colorType=skia.kRGBA_8888_ColorType)
# ---------- sonido
def audio():
    sr=48000; N=int(DUR*sr)+sr; v=np.zeros(N); fx=np.zeros(N); mu=np.zeros(N); R=np.random.default_rng(1)
    def add(b,x,a,g=1.): i=max(0,int(a*sr)); x=x[:N-i]; b[i:i+len(x)]+=x*g
    tt=lambda d:np.arange(int(d*sr))/sr
    def sw(f0,f1,d,dec): q=tt(d); f=f0*(f1/f0)**(q/d); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-q*dec)*np.minimum(1,q*400)
    def noise(d,lo,hi,env): n=int(d*sr); X=np.fft.rfft(R.normal(size=n)); f=np.fft.rfftfreq(n,1/sr); X[(f<lo)|(f>hi)]=0; x=np.fft.irfft(X,n); x/=abs(x).max(); return x*env(np.arange(n)/n)
    pop=lambda k=1:sw(260*k,900*k,.09,28); boing=lambda:sw(170,420,.45,7)*(1+.6*np.sin(2*np.pi*19*tt(.45)))
    whoosh=lambda d=.35:noise(d,500,5000,lambda p:np.sin(np.pi*p)**2); ding=lambda f=1320:sum(np.sin(2*np.pi*f*m*tt(.9))*np.exp(-tt(.9)*(5+m*2))/m for m in(1,2.76,5.4))
    gulp=lambda:sw(420,110,.16,12); buzz=lambda:np.sign(np.sin(2*np.pi*150*tt(.35)))*.4*np.exp(-tt(.35)*3); shut=lambda:noise(.09,1500,9000,lambda p:(1-p)**2)
    for i,h in enumerate(IN): add(fx,pop(.7+.05*i),h+.25,.28)
    add(fx,noise(.3,60,900,lambda p:(1-p)**3),SLAM,.9); add(fx,noise(.12,1500,5000,lambda p:(1-p)**2),SLAM,.2)
    for i in range(5): add(fx,noise(.05,100,700,lambda p:(1-p)**2),SLAM+.35+i*.12,.3)
    add(fx,pop(1),T["R2"]+.35,.3)
    for k in "TBNDEF": add(fx,whoosh(),S[k]-.17,.25)
    pass
    for m in MSG: add(fx,pop(1.2),m[0],.3); add(fx,ding(1174),m[0]+.04,.07)
    for i in range(4): add(fx,sw(660,650,.13,3)+sw(880,870,.13,3),T["B2"]+.95+i*.2,.08)
    d=D["B3"]+.45; add(fx,sw(120,520,d,.2)*np.linspace(.2,1,int(d*sr)),T["B3"],.12)
    add(fx,boing(),T["C0"],.25)
    for i,z in enumerate(TAP): add(fx,pop(1.3),z,.35); add(fx,ding([880,1108,1320][i]),z+.03,.13)
    for z in(T["D0"]+1.0,T["D0"]+2.55): add(fx,shut(),z,.5); add(fx,shut(),z+.1,.3)
    for e in EAT: add(fx,whoosh(.4),e-.45,.12); add(fx,gulp(),e,.45)
    q=tt(.45); add(fx,np.tanh(3*np.sin(2*np.pi*np.cumsum(95-50*q/.45+18*np.sin(2*np.pi*31*q))/sr))*np.sin(np.pi*q/.45)**.5,EAT[-1]+.3,.28)
    add(fx,whoosh(1.1),FRE-1.2,.3); add(fx,noise(.3,1800,4200,lambda p:(1-p)),FRE,.22); add(fx,buzz(),FRE+.35,.25)
    for i in range(6): add(fx,boing(),T["E1"]+i*.17,.13)
    add(fx,sw(1200,300,.7,.5),T["E2"]+.05,.09); add(fx,ding(1568),CATCH,.25); add(fx,ding(2093),CATCH+.12,.2)
    for i in range(4): add(fx,noise(.03,2000,6000,lambda p:(1-p)**3),MID-1.2+i*.3,.25)
    for f in(1046,1318,1568): add(fx,ding(f),MID,.16)
    add(fx,noise(.5,300,9000,lambda p:(1-p)**4),MID,.4); add(fx,pop(1.4),T["F2"]+.35,.35)
    def pluck(f,d=.5):
        n=int(sr/f); b=R.uniform(-1,1,n); b=(b+np.roll(b,1))/2; o=np.empty(int(d*sr)); 
        for i in range(0,len(o),n): m=min(n,len(o)-i); o[i:i+m]=b[:m]; b=.996*.5*(b+np.roll(b,-1))
        return o*np.minimum(1,(d-np.arange(len(o))/sr)*20)
    beat=60/104; ch=[(130.8,[523.3,659.3,784]),(110,[440,523.3,659.3]),(87.3,[440,523.3,698.5]),(98,[493.9,587.3,784])]; b=0
    while b*beat<DUR-.3:
        r,cs=ch[(b//4)%4]; a=b*beat
        if b%2==0: add(mu,pluck(r if b%4==0 else r*1.5,.45),a,.9)
        else: [add(mu,pluck(f,.22),a+j*.008,.38) for j,f in enumerate(cs)]
        add(mu,pluck(cs[(b*2)%3]*(2 if b%8>5 else 1),.2),a+beat/2,.35); add(mu,noise(.04,5000,12000,lambda p:(1-p)**3),a+beat/2,.12); b+=1
    v[:min(N,len(VOZ))]+=VOZ[:min(N,len(VOZ))]/np.sqrt(np.mean(VOZ[np.abs(VOZ)>.02]**2))*.13
    e=np.convolve(np.abs(v),np.ones(6000)/6000,"same"); duck=1-.55*np.clip(e/.04,0,1)
    mix=v*1.0+fx*.34*(.6+.4*duck)+mu*.10*duck; mix=mix[:int(DUR*sr)]; mix[-14400:]*=np.linspace(1,0,14400)
    sf.write("mix.wav",mix/np.abs(mix).max()*.9,sr); print("dur",DUR)
if sys.argv[1]=="check":
    from PIL import Image
    ts=eval(sys.argv[2],globals()); n=len(ts); sh=Image.new("RGB",(6*330,((n+5)//6)*586),(128,)*3)
    for i,z in enumerate(ts): sh.paste(Image.fromarray(frame(z)).convert("RGB").resize((324,576)),(i%6*330,i//6*586))
    sh.save("sk.png"); print(DUR)
elif sys.argv[1]=="part":
    a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
    p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgba","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-threads","1","-vf","scale=out_color_matrix=bt709,format=yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","tmp_"+o],stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename("tmp_"+o,o)
elif sys.argv[1]=="cover":
    from PIL import Image
    z=skia.Surface(W,H); c=z.getCanvas(); consulta(c,1.0); divan(c); phone(c,370,1160,1.1,"revienta",1.0,.66,-68,arms=((-330,-90),(350,80)),blink=False); terapeuta(c,850,1140,1.0,.92)
    for i,l in enumerate(["Tu móvil","va a terapia"]):
        with at(c,540,330+i*150,1,-2): text(c,l,0,0,126,WH,38); text(c,l,0,0,126,"#FFE14D" if i else WH)
    Image.fromarray(z.toarray(colorType=skia.kRGBA_8888_ColorType)).convert("RGB").save("portada-reel-whatsapp-terapia.jpg",quality=93)
else: audio()
