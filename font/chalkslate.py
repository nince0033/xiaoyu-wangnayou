"""粉笔字形 Chalk Slate CN：把每个字拆成一笔一笔的窄带（左边线、右边线）。
照搬 assets/chalkslate/build_font_original.py 的笔画、随机数顺序和轮廓算法，结果和 ChalkSlateCN-Regular.ttf 一致，只是没有把各笔合并。
汉字中线来自 Hanzi Writer Data 2.0.1 / Make Me a Hanzi，Copyright (C) 1999 Arphic Technology Co., Ltd.，按 Arphic Public License 使用（assets/chalkslate/ARPHICPL.TXT）。
2026-12-24 改动：去掉生成字体文件的部分，加上 strokes()，给游戏逐笔取轮廓；数字、字母、标点的弧线补密（curve），汉字没有动。"""
import gzip,json,math,os,random
_A=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'assets','chalkslate')
han=json.loads(gzip.open(os.path.join(_A,'medians.json.gz')).read().decode('utf-8')); han.pop('__notice',None)
sym=json.loads(open(os.path.join(_A,'symbols.json'),encoding='utf-8').read())
PI=math.pi
def ring(x,y,rx,ry):
 return [(x+rx*math.cos(i*PI/10),y+ry*math.sin(i*PI/10)) for i in range(21)]
sym.update({
 '…':[[(x,375),(x+5,347)] for x in (206,506,806)],'·':[[(507,415),(500,370)]],
 '“':[[(x+75,750),(x,658),(x+29,555)] for x in (312,568)],
 '”':[[(x,750),(x+35,660),(x-40,571)] for x in (354,605)],
 '《':[[(510,789),(199,421),(521,25)],[(838,796),(442,408),(801,18)]],
 '》':[[(230,784),(558,401),(210,24)],[(490,789),(819,394),(487,22)]],
 '【':[[(685,796),(372,796),(361,7),(683,16)]],
 '】':[[(341,796),(666,796),(671,9),(347,6)]],
 '；':[[(518,582),(529,548)],[(530,236),(523,165),(433,70)]],
 ',':[[(530,180),(523,118),(440,24)]],':':[[(504,542),(511,508)],[(503,211),(510,176)]],
 ';':[[(504,542),(511,508)],[(536,222),(527,136),(440,44)]],
 '/':[[(731,773),(294,50)]], '\\':[[(295,760),(737,25)]],
 '!':[[(518,722),(496,260)],[(494,142),(496,110)]], '?':sym['？'],
 '*': [[(512,671),(508,225)],[(305,577),(710,338)],[(315,325),(703,572)]],
 '_':[[(227,24),(787,20)]], '|':[[(508,803),(514,-39)]],
 "'":[[(521,750),(497,586)]], '"':[[(443,750),(426,589)],[(592,745),(575,578)]],
 '[':[[(652,751),(404,750),(397,19),(644,19)]],']':[[(388,750),(619,751),(623,15),(380,26)]],
 '{':[[(657,772),(539,720),(524,480),(395,402),(511,352),(521,112),(628,20)]],
 '}':[[(381,765),(482,711),(511,489),(631,404),(511,333),(485,106),(391,20)]],
 '<':[[(717,654),(269,391),(720,149)]],'>':[[(302,683),(758,385),(296,151)]],
 '#':[[(456,740),(347,70)],[(694,726),(585,84)],[(238,513),(791,528)],[(220,282),(776,309)]],
 '^':[[(289,411),(509,699),(743,397)]],'~':[[(183,338),(284,451),(374,462),(620,326),(743,345),(820,450)]],
 '`':[[(478,778),(555,630)]],
 '$':[[(707,610),(622,701),(391,681),(300,534),(372,443),(635,356),(709,239),(649,145),(417,106),(283,176)],[(529,804),(493,37)]],
 '&':[[(827,127),(391,502),(359,616),(429,712),(564,723),(636,658),(579,525),(332,328),(277,206),(385,115),(562,132),(765,446)]],
 '@':[ring(510,390,146,168),[(665,549),(656,239),(748,243),(855,357),(849,547),(690,714),(427,747),(196,589),(136,368),(233,137),(462,42),(690,82)]],
 '￥':[[(220,742),(504,430),(790,755)],[(254,416),(769,434)],[(257,277),(759,290)],[(514,431),(504,49)]],
 '★':[[(512,800),(617,518),(934,498),(681,304),(765,-1),(505,175),(240,2),(333,310),(98,507),(408,514),(512,800)]],
 '√':[[(129,367),(349,101),(904,785)]],'✓':[[(116,413),(332,145),(920,745)]],
 '↑':[[(512,31),(513,770)],[(241,494),(511,777),(782,488)]],
 '→':[[(92,399),(920,414)],[(623,690),(927,412),(636,147)]]
})
for ch,target in {'（':'(','）':')','％':'%','＋':'+','－':'-','＝':'=','−':'-','～':'~','¥':'￥','☆':'★','‘':"'",'’':"'"}.items():sym[ch]=sym[target]
for ch,target in [('←','→'),('↓','↑')]:
 sym[ch]=[[(1024-x,800-y) for x,y in line] for line in sym[target]]
for d in range(10):sym[chr(0xff10+d)]=sym[str(d)]
# Original alphabet. Digits in pairs are local x and y in a 0–9 grid.
letters={
'A':'19215989 2666','B':'19106182735313 13638587794919','C':'821130105081 1116285978','D':'191050726686594919','E':'80101979 1464','F':'801019 1464',
'G':'821130105081 11162859898454','H':'1019 8089 1484','I':'2070 5059 2979','J':'2080 6068492817','K':'1019 801489','L':'101979',
'M':'1910558099','N':'19108980','O':'4021111728496887816040','P':'19106082745314','Q':'4021111728496887816040 5689','R':'19106082745314 4489','S':'8120101224537487692918','T':'1080 4049','U':'101729597880','V':'104980','W':'0019457980','X':'1089 8019','Y':'104580 4549','Z':'10801989',
'a':'7379592817254374','b':'1019 15336486794918','c':'734325172869','d':'8089 74432617295988','e':'176575633315173979','f':'81301019 0464','g':'7379592817254374 797a5b2b','h':'1019 1533637479','i':'4042 4449','j':'5152 54593b1b','k':'1019 731679','l':'414958','m':'1319 15334449 45638489',
'n':'1319 1533637479','o':'432416273969787543','p':'131b 15336486794918','q':'737b 73432517295978','r':'1319 163363','s':'7333143556886929','t':'41495978 1373','u':'13172959787379','v':'134973','w':'0319457993','x':'1379 7319','y':'1349 73492b0b','z':'13731979'}
# Fix intersections and round the skeletons of common capitals.
letters.update({'A':'194089 2666','C':'8250211117285988','D':'191050718387694919','G':'82502111172859888454','M':'1910458099','W':'0019457990','O':'4021111628496887816040','Q':'4021111628496887816040 5689','F':'801019 1464','U':'101729597880','a':'7379 74432517295978'})
for c,cmd in letters.items():
 rows=[]
 for seq in cmd.split():
  assert len(seq)%2==0
  rows.append([(512+(int(seq[i],16)-4.5)*65,722-int(seq[i+1],16)*69) for i in range(0,len(seq),2)])
 coords=[x for row in rows for x,y in row]
 offset=512-(min(coords)+max(coords))/2
 sym[c]=[[(x+offset,y) for x,y in row] for row in rows]
def unit(a,b):
 dx=b[0]-a[0];dy=b[1]-a[1];d=math.hypot(dx,dy) or 1
 return dx/d,dy/d
def curve(p,n=4):
 """数字字母的中线点太稀，放大后是折线：沿原来的点补出弧线，真正的尖角（转弯大于 55 度）保留"""
 if len(p)<3:return p
 closed=math.dist(p[0],p[-1])<30; m=len(p); T=[]
 for i in range(m):
  a=p[i-1] if i else (p[-2] if closed else p[0]); b=p[i+1] if i<m-1 else (p[1] if closed else p[-1])
  u=unit(a,p[i]); v=unit(p[i],b); T.append(None if u[0]*v[0]+u[1]*v[1]<.57 else unit((0,0),(u[0]+v[0],u[1]+v[1])))
 o=[p[0]]
 for i in range(m-1):
  a,b=p[i],p[i+1]; d=math.dist(a,b); c=unit(a,b); s=T[i] or c; e=T[i+1] or c
  for j in range(1,n+1):
   t=j/n; h=(1+2*t)*(1-t)**2,t*(1-t)**2*d,t*t*(3-2*t),t*t*(t-1)*d
   o.append(tuple(h[0]*a[k]+h[1]*s[k]+h[2]*b[k]+h[3]*e[k] for k in (0,1)))
 return o
def outline(path,width,rng,step=49):
 pts=[]
 for p in path:
  if not pts or math.dist(p,pts[-1])>1:pts.append(p)
 if not pts:return []
 if len(pts)==1:pts.append((pts[0][0]+2,pts[0][1]-2))
 # Smooth corners locally, preserving the short hooks.
 p=[pts[0]]
 for a,b,c in zip(pts,pts[1:],pts[2:]):
  x,y=unit(b,a);u,v=unit(b,c);r=min(13,math.dist(a,b)*.2,math.dist(b,c)*.2)
  if x*u+y*v>-.80:
   p.extend([(b[0]+x*r,b[1]+y*r),(b[0]+u*r,b[1]+v*r)])
  else:p.append(b)
 p.append(pts[-1]);s=[];length=0
 for a,b in zip(p,p[1:]):
  d=math.dist(a,b);n=max(1,round(d/step))
  for j in range(n):
   f=j/n;s.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,length+d*f))
  length+=d
 s.append((*p[-1],length))
 phase=rng.random()*6.28;lo=[];hi=[];w=width*(.467+.064*rng.random())
 for j,(x,y,l) in enumerate(s):
  dx,dy=unit(s[max(0,j-1)],s[min(j+1,len(s)-1)])
  r=w*(.971+.077*max(0,-dy)+.055*math.sin(l*.024+phase)+.028*math.cos(l*.05))*(.85 if j==len(s)-1 and length>85 else 1)
  if not j:shift=.18+.27*math.sin(phase);cap=-.46
  elif j==len(s)-1:shift=-.14-.32*math.cos(phase);cap=.40
  else:shift=cap=0
  wave=1.4*math.sin(l*.027+phase)
  for side,arr in ((1,lo),(-1,hi)):
   a=r*(cap+side*shift);b=side*(r+rng.uniform(-1.45,1.45))+wave
   arr.append((round(x+dx*a-dy*b),round(y+dy*a+dx*b)))
 return lo+hi[::-1]
def strokes(ch):
 """返回 每一笔 [(左x,左y,右x,右y),...]，单位和字体一样：1024 一个字，y 向上"""
 cjk=ch in han; src=han[ch] if cjk else sym[ch]
 rng=random.Random(ord(ch)*1729+17); advance=1024
 if cjk:
  w=max(30,46-max(0,len(src)-8)*.92)
  slant=.057+rng.uniform(-.026,.026);rot=rng.uniform(-.025,.025);rise=rng.uniform(-12,12)
  allpts=[p for ps in src for p in ps]
  k=min(.969,461/max(max(abs(p[0]-512) for p in allpts),1),473/max(max(abs(p[1]-390) for p in allpts),1))
  def tr(a,b):return (512+k*(a-512)+slant*(b-390),385+rise+k*(b-390)+rot*(a-512))
 else:
  w=44
  if ch.isascii() or ch in '÷×−¥→←↑↓√✓':
   advance=590 if ch.isdigit() else max(300,round(max(p[0] for st in src for p in st)-min(p[0] for st in src for p in st)+155))
   if ch in '+=×÷-−':advance=675
   if ch in 'ilI':advance=315
   if ch in 'mwMW':advance=790
  def tr(a,b):return (a-512+advance*.5+.036*(b-390),b)
 out=[]
 for st in src:
  pts=[tr(*pt) for pt in st]; poly=outline(pts if cjk else curve(pts),w,rng,49 if cjk else 20); n=len(poly)//2
  if n>1:out.append([(*poly[i],*poly[-1-i]) for i in range(n)])
 return out
