import json,sys,math,collections
import numpy as np
from PIL import Image,ImageDraw
D,OUT=sys.argv[1],sys.argv[2]
K=.36;LA0,LO0=51.0480,3.7200;LAT=(51.0150,51.0665);LON=(3.6905,3.7430)
def P(lat,lon):return((lon-LO0)*69900*K,-(lat-LA0)*111200*K)
X0,Z0=P(LAT[1],LON[0]);X1,Z1=P(LAT[0],LON[1]);W,H=int(X1-X0),int(Z1-Z0);print('world m',W,H)
SM=set('''Korenmarkt|Graslei|Korenlei|Veldstraat|Kraanlei|Oudburg|Vrijdagmarkt|Langemunt|Hoogpoort|Belfortstraat|Botermarkt|Sint-Baafsplein|Limburgstraat|Kouter|Zonnestraat|Nederkouter|Savaanstraat|Brabantdam|Vlaanderenstraat|Lammerstraat|Sint-Pietersnieuwstraat|Overpoortstraat|Sint-Pietersplein|Kammerstraat|Groenebriel|Sint-Veerleplein|Geldmunt|Burgstraat|Onderbergen|Oude Houtlei|Sint-Michielsplein|Sint-Michielshelling|Hoogstraat|Cataloniëstraat|Emile Braunplein|Gouden Leeuwplein|Predikherenlei|Ajuinlei|Lange Steenstraat|Sluizeken|Koophandelsplein|Henri Dunantlaan|Watersportlaan|Corneel Heymanslaan|Volderstraat|Rekelingestraat|Lievestraat|Zwijnaardsesteenweg|Kortrijksepoortstraat|Kunstlaan|Heuvelpoort|Coupure Links|Coupure Rechts|Rozier|Sint-Kwintensberg|Bagattenstraat|Walpoortstraat|Ketelvest|Kuiperskaai'''.split('|'))
els=json.load(open(D+'/net.json'))['elements']
roads=[];tram=[];area=[]
for w in els:
    t=w['tags'];h=t.get('highway','')
    if t.get('railway')=='tram':tram.append([P(p['lat'],p['lon']) for p in w['geometry']]);continue
    if not h:area.append(w);continue
    big=h.split('_')[0] in('primary','secondary','tertiary')
    if not(big or t.get('name') in SM):continue
    if t.get('tunnel')=='yes' or t.get('area')=='yes':continue
    c=3 if h[:3] in('pri','sec') else 2 if h[:3]=='ter' else 1
    roads.append((c,t.get('name',''),t.get('surface','') in('sett','cobblestone','unhewn_cobblestone','paving_stones') and 1 or 0,[P(p['lat'],p['lon']) for p in w['geometry']]))
# verplichte verbindingen: kortste weg over het volledige stratennet
import heapq
VG=collections.defaultdict(list)
for w in els:
    t=w['tags'];h=t.get('highway','')
    if not h or t.get('tunnel')=='yes':continue
    f={'pri':1.15,'sec':1,'ter':1,'cyc':1.5}.get(h[:3],1.1);s=1 if t.get('surface','') in('sett','cobblestone','unhewn_cobblestone','paving_stones') else 0
    g=[(p['lat'],p['lon']) for p in w['geometry']]
    for a,b in zip(g,g[1:]):
        L=math.dist(P(*a),P(*b));VG[a].append((b,L*f,t.get('name',''),s));VG[b].append((a,L*f,t.get('name',''),s))
# grootste samenhangende deel
best=set();todo=set(VG)
while todo:
    c={todo.pop()};st=list(c)
    while st:
        for v,*_ in VG[st.pop()]:
            if v not in c:c.add(v);st.append(v)
    todo-=c
    if len(c)>len(best):best=c
def nn(q):x=P(*q);return min(best,key=lambda v:math.dist(P(*v),x))
WP=dict(KM=(51.0545,3.7220),VM=(51.0570,3.7262),GR=(51.0543,3.7207),KO=(51.0545,3.7200),KL=(51.0573,3.7233),SV=(51.0567,3.7213),OB=(51.0582,3.7247),SL=(51.0606,3.7275),LU=(51.0622,3.7212),BG=(51.0566,3.7178),DA=(51.0563,3.7400),BE=(51.0538,3.7254),VE=(51.0500,3.7222),BA=(51.0528,3.7265),
 HB=(51.0312,3.7230),UZ=(51.0236,3.7262),UW=(51.0240,3.7203),MM=(51.0262,3.7020),ST=(51.0362,3.7110),SS=(51.0255,3.7120),PA=(51.0490,3.7005),WE=(51.0400,3.6960),NW=(51.0600,3.7090),BR=(51.0590,3.7170),UE=(51.0290,3.7290),MZ=(51.0225,3.7060),HK=(51.0560,3.7240),VL=(51.0520,3.7300),AR=(51.0527,3.7210))
for ch in('VE KM SV KL VM BE KM','SV BG','VM SL LU BR BG','LU NW','OB SL','KL OB','SL DA','KM HK VM','GR KO','KM GR','GR AR VE','VM DA','BE BA VL','HB UW UZ UE HB','UW SS MM ST','UZ MZ MM WE PA','SS ST','HB SS'):
    ch=ch.split()
    for a,b in zip(ch,ch[1:]):
        s,e=nn(WP[a]),nn(WP[b]);dd={s:0};pv={};hq=[(0,s)]
        while hq:
            d0,u=heapq.heappop(hq)
            if u==e:break
            if d0>dd[u]:continue
            for v,L,n,sf in VG[u]:
                if d0+L<dd.get(v,1e9):dd[v]=d0+L;pv[v]=(u,n,sf);heapq.heappush(hq,(d0+L,v))
        if e not in dd:print('NO PATH',a,b);continue
        while e!=s:u,n,sf=pv[e];roads.append((1,n,sf,[P(*u),P(*e)]));e=u
for n,s,g in(('UZ Gent',0,[(794,1715),(860,1722),(925,1690),(925,1600),(882,1517)]),('Buitenring',0,[(354,1705),(300,1660),(245,1680),(250,1770),(310,1815),(390,1835)]),('Graslei',1,[(772,499),(774,470),(778,440),(806,427)])):roads.append((1,n,s,[(x+X0,z+Z0) for x,z in g]))
R=5
im=Image.new('1',(W,H));d=ImageDraw.Draw(im)
for c,n,s,g in roads:
    q=[(x-X0,z-Z0) for x,z in g];d.line(q,fill=1,width=2*R,joint='curve')
    for x,z in q:d.ellipse((x-R,z-R,x+R,z+R),fill=1)
A=np.array(im).astype(np.uint8);A[0]=A[-1]=0;A[:,0]=A[:,-1]=0
# gaten (te kleine blokken) vullen
from collections import deque
seen=A.copy();filled=0
for y in range(H):
    for x in np.nonzero(seen[y]==0)[0]:
        if seen[y,x]:continue
        q=deque([(y,x)]);seen[y,x]=1;cells=[]
        while q:
            a,b=q.popleft();cells.append((a,b))
            for e,f in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                if 0<=e<H and 0<=f<W and not seen[e,f]:seen[e,f]=1;q.append((e,f))
        if len(cells)<380:
            filled+=1
            for a,b in cells:A[a,b]=1
print('small blocks merged',filled)
def thin(I):
    while True:
        ch=0
        for st in(0,1):
            P2=np.roll(I,1,0);P6=np.roll(I,-1,0);P4=np.roll(I,-1,1);P8=np.roll(I,1,1);P3=np.roll(P2,-1,1);P9=np.roll(P2,1,1);P5=np.roll(P6,-1,1);P7=np.roll(P6,1,1)
            s=[P2,P3,P4,P5,P6,P7,P8,P9];B=sum(s);T=sum(((s[i]==0)&(s[(i+1)%8]==1)).astype(int) for i in range(8))
            m=(I==1)&(B>=2)&(B<=6)&(T==1)
            m&=((P2*P4*P6==0)&(P4*P6*P8==0)) if st==0 else ((P2*P4*P8==0)&(P2*P6*P8==0))
            ch+=m.sum();I=I.copy();I[m]=0
        if not ch:return I
I=thin(A);ys,xs=np.nonzero(I);px=set(zip(xs.tolist(),ys.tolist()))
def nb(p):
    x,y=p;o=[q for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if q in px]
    for dx,dy in((1,1),(1,-1),(-1,1),(-1,-1)):
        if (x+dx,y+dy) in px and (x+dx,y) not in px and (x,y+dy) not in px:o.append((x+dx,y+dy))
    return o
deg={p:len(nb(p)) for p in px};J={p for p in px if deg[p]!=2}
G=[];vis=set()
for p in J:
    for q in nb(p):
        if (p,q) in vis:continue
        path=[p,q];vis.add((p,q))
        while path[-1] not in J:
            n=[r for r in nb(path[-1]) if r!=path[-2]]
            if not n:break
            path.append(n[0])
        vis.add((path[-1],path[-2]));G.append([(x+.5+X0,y+.5+Z0) for x,y in path])
# knopen samenvoegen (korte randen ineenklappen)
par={}
def fd(a):
    par.setdefault(a,a)
    while par[a]!=a:a=par[a]
    return a
ln=lambda g:sum(math.dist(a,b) for a,b in zip(g,g[1:]))
for g in G:
    fd(g[0]);fd(g[-1])
    if ln(g)<11:par[fd(g[0])]=fd(g[-1])
cl=collections.defaultdict(list)
for a in list(par):cl[fd(a)].append(a)
ctr={r:(sum(x for x,_ in v)/len(v),sum(y for _,y in v)/len(v)) for r,v in cl.items()}
E=[]
for g in G:
    a,b=fd(g[0]),fd(g[-1])
    if a==b and ln(g)<60:continue
    E.append([a,b,[ctr[a]]+g[3:-3]+[ctr[b]]])
# doodlopende takken weg, dan grootste component
while True:
    dg=collections.Counter()
    for a,b,_ in E:dg[a]+=1;dg[b]+=1
    n=[e for e in E if dg[e[0]]>1 and dg[e[1]]>1]
    if len(n)==len(E):break
    E=n
adj=collections.defaultdict(set)
for a,b,_ in E:adj[a].add(b);adj[b].add(a)
best=set();todo=set(adj)
while todo:
    s={todo.pop()};st=list(s)
    while st:
        for v in adj[st.pop()]:
            if v not in s:s.add(v);st.append(v)
    todo-=s
    if len(s)>len(best):best=s
E=[e for e in E if e[0] in best]
# graad-2 knopen ineenrijgen
while True:
    inc=collections.defaultdict(list)
    for i,e in enumerate(E):inc[e[0]].append(i);inc[e[1]].append(i)
    k=next((v for v,l in inc.items() if len(l)==2 and l[0]!=l[1]),None)
    if k is None:break
    i,j=inc[k];a,b=E[i],E[j]
    pa=a[2] if a[1]==k else a[2][::-1];sa=a[0] if a[1]==k else a[1]
    pb=b[2] if b[0]==k else b[2][::-1];sb=b[1] if b[0]==k else b[0]
    E=[e for q,e in enumerate(E) if q not in(i,j)]+[[sa,sb,pa+pb[1:]]]
def smooth(g):
    # hersample op ~5 m met glad venster
    c=[0]
    for a,b in zip(g,g[1:]):c.append(c[-1]+math.dist(a,b))
    n=max(1,round(c[-1]/5));o=[]
    ax=np.array(g);cc=np.array(c);t=np.linspace(0,c[-1],max(n*5,2)+1)
    X=np.interp(t,cc,ax[:,0]);Z=np.interp(t,cc,ax[:,1])
    for _ in range(60):
        X[1:-1]=(X[:-2]+2*X[1:-1]+X[2:])/4;Z[1:-1]=(Z[:-2]+2*Z[1:-1]+Z[2:])/4
    idx=np.linspace(0,len(X)-1,n+1).round().astype(int)
    pts=[(X[i],Z[i]) for i in idx]
    def dp(a,b):
        if b<a+2:return[]
        p,q=pts[a],pts[b];L=math.dist(p,q) or 1
        m,mi=max((abs((q[0]-p[0])*(pts[i][1]-p[1])-(q[1]-p[1])*(pts[i][0]-p[0]))/L,i) for i in range(a+1,b))
        return dp(a,mi)+[mi]+dp(mi,b) if m>.35 else []
    if a_eq(pts):return pts
    return [pts[i] for i in [0]+dp(0,len(pts)-1)+[len(pts)-1]]
def a_eq(p):return len(p)<3
# naam/klasse/oppervlak per rand via stemming op dichtstbijzijnde echte straat
grid=collections.defaultdict(list)
def addg(g,v):
    for (x,z),(u,w) in zip(g,g[1:]):
        L=math.dist((x,z),(u,w));n=int(L/3)+1
        for i in range(n):
            a,b=x+(u-x)*i/n,z+(w-z)*i/n;grid[int(a//10),int(b//10)].append((a,b,v,math.atan2(w-z,u-x)))
for r in roads:addg(r[3],(r[0],r[1],r[2]))
for g in tram:addg(g,'T')
def near(x,z):
    for i in(-1,0,1):
        for j in(-1,0,1):yield from grid.get((int(x//10)+i,int(z//10)+j),())
ids={};nodes=[];out=[]
for a,b,g in E:
    for v,p in((a,g[0]),(b,g[-1])):
        if v not in ids:ids[v]=len(nodes);nodes.append([round(p[0],1),round(p[1],1)])
    s=smooth(g);nm=collections.Counter();cc=collections.Counter();sf=[];tr=[]
    c=0
    for p,q in zip(s,s[1:]):
        L=math.dist(p,q);n=int(L/4)+1;an=math.atan2(q[1]-p[1],q[0]-p[0])
        for i in range(n):
            x,z=p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n;b1=None;bt=99
            for u,w,v,t in near(x,z):
                if abs(math.sin(t-an))>.5:continue
                D2=math.hypot(u-x,w-z)
                if v=='T':bt=min(bt,D2)
                elif b1 is None or D2<b1[0]:b1=(D2,v)
            tr.append(bt<6)
            if b1 and b1[0]<9:nm[b1[1][1]]+=1;cc[b1[1][0]]+=1;sf.append(b1[1][2])
    nm.pop('',None)
    out.append({'a':ids[a],'b':ids[b],'n':nm.most_common(1)[0][0] if nm else '','c':cc.most_common(1)[0][0] if cc else 1,'k':int(bool(sf) and sum(sf)/len(sf)>.5),'t':int(sum(tr)/len(tr)>.6),'p':[[round(x,1),round(z,1)] for x,z in s]})
print('nodes',len(nodes),'edges',len(out),'km',round(sum(ln(e['p']) for e in out)/1000,1),'tram km',round(sum(ln(e['p']) for e in out if e['t'])/1000,1),'pts',sum(len(e['p']) for e in out))
# water/park-polygonen
def rings(w):
    if w['type']=='way':return[[P(p['lat'],p['lon']) for p in w['geometry']]]
    seg=[[P(p['lat'],p['lon']) for p in m['geometry']] for m in w['members'] if m.get('role')!='inner' and m.get('geometry')];o=[]
    while seg:
        r=seg.pop()
        while r[0]!=r[-1]:
            for i,s in enumerate(seg):
                if s[0]==r[-1]:r+=s[1:];seg.pop(i);break
                if s[-1]==r[-1]:r+=s[::-1][1:];seg.pop(i);break
            else:break
        o.append(r)
    return o
def clip(r):
    for ax,lim,sg in((0,X0-60,1),(0,X1+60,-1),(1,Z0-60,1),(1,Z1+60,-1)):
        o=[]
        for i in range(len(r)):
            a,b=r[i-1],r[i];ia,ib=sg*(a[ax]-lim)>=0,sg*(b[ax]-lim)>=0
            if ia!=ib:
                t=(lim-a[ax])/(b[ax]-a[ax]);o.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
            if ib:o.append(b)
        r=o
        if len(r)<3:return[]
    return r
def simp(r,e):
    o=[r[0]]
    for p in r[1:]:
        if math.dist(p,o[-1])>e:o.append(p)
    return[[round(x,1),round(z,1)] for x,z in o]
ar=lambda r:abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/2
wat=[];prk=[]
for w in area:
    iw=w['tags'].get('natural')=='water'
    for r in rings(w):
        r=clip(r)
        if len(r)<3 or ar(r)<(60 if iw else 900):continue
        s=simp(r,2 if iw else 5)
        if len(s)>3:(wat if iw else prk).append(s)
print('water',len(wat),sum(map(len,wat)),'park',len(prk),sum(map(len,prk)))
PL={'hub':(51.03118,3.72368),'lucas':(51.06259,3.72077),'palfijn':(51.04955,3.69954),'uz':(51.02348,3.72739),'mm':(51.02568,3.70098),'soup':(51.04819,3.72863),
'gravensteen':(51.05718,3.72065),'belfort':(51.05366,3.72479),'niklaas':(51.05398,3.72293),'baafs':(51.05298,3.72719),'michiel':(51.0535,3.71981),'boeken':(51.04496,3.72542),'abdij':(51.04178,3.72702),'station':(51.0357,3.7105),
'a1':(51.04982,3.72373),'a2':(51.05046,3.7272),'a3':(51.05285,3.71944),'a4':(51.05245,3.72115),'a5':(51.05616,3.71314),'a6':(51.04635,3.71837)}
pl={}
allp=[(e,p,q) for e in out for p,q in zip(e['p'],e['p'][1:])]
for k,v in PL.items():
    x,z=P(*v);bd=(1e9,)
    for e,p,q in allp:
        L2=(q[0]-p[0])**2+(q[1]-p[1])**2 or 1;t=max(0,min(1,((x-p[0])*(q[0]-p[0])+(z-p[1])*(q[1]-p[1]))/L2))
        D2=math.hypot(p[0]+(q[0]-p[0])*t-x,p[1]+(q[1]-p[1])*t-z)
        if D2<bd[0]:bd=(D2,e['n'])
    pl[k]=[round(x,1),round(z,1)];print(k,pl[k],'dist to road',round(bd[0],1),bd[1])
for e in out:
    if e['n'] in('Veldstraat','Nederkouter','Kortrijksepoortstraat','Koningin Elisabethlaan'):e['t']=1
pl['uz']=[round(945+X0,1),round(1650+Z0,1)];pl['mm']=[round(228+X0,1),round(1720+Z0,1)]
json.dump({'b':[round(v) for v in(X0,Z0,X1,Z1)],'nodes':nodes,'edges':out,'water':wat,'park':prk,'pl':pl},open(OUT,'w'),separators=(',',':'),ensure_ascii=False)
import os;print('KB',os.path.getsize(OUT)//1024)
im=Image.new('RGB',(W,H),'#dcd6c8');d=ImageDraw.Draw(im);T=lambda g:[(x-X0,z-Z0) for x,z in g]
for r in prk:d.polygon(T(r),fill='#b9d3a4')
for r in wat:d.polygon(T(r),fill='#6fb3d0')
for e in out:d.line(T(e['p']),fill='#b04a2a' if e['t'] else '#fff' if not e['k'] else '#cbb48a',width=8 if e['c']>1 else 6)
for x,z in nodes:d.ellipse((x-X0-4,z-Z0-4,x-X0+4,z-Z0+4),fill='#333')
for k,(x,z) in pl.items():d.ellipse((x-X0-6,z-Z0-6,x-X0+6,z-Z0+6),fill='#00c853');d.text((x-X0+8,z-Z0-5),k,fill='#000')
im.save(OUT+'.png')
