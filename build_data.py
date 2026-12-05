import json, math, sys
from PIL import Image
D=sys.argv[1]; Z=14; X0,Y0=5030,8863
im=Image.new('RGB',(1024,1024))
for i in range(4):
  for j in range(4): im.paste(Image.open(f'{D}/t_{X0+i}_{Y0+j}.png').convert('RGB'),(i*256,j*256))
px=im.load()
def elev(lat,lon):
  n=2**Z; x=((lon+180)/360*n-X0)*256; r=math.radians(lat); y=((1-math.asinh(math.tan(r))/math.pi)/2*n-Y0)*256
  x0,y0=int(x),int(y); fx,fy=x-x0,y-y0
  def h(a,b): R,G,B=px[min(a,1023),min(b,1023)]; return R*256+G+B/256-32768
  return (h(x0,y0)*(1-fx)+h(x0+1,y0)*fx)*(1-fy)+(h(x0,y0+1)*(1-fx)+h(x0+1,y0+1)*fx)*fy
LAT0,LON0=-14.629,-69.445
MY=111320; MX=111320*math.cos(math.radians(LAT0))
def loc(lat,lon): return ((lon-LON0)*MX, -(lat-LAT0)*MY)  # x east, z south
HALF=3000; N=241
grid=[]; 
for j in range(N):
  for i in range(N):
    x=-HALF+2*HALF*i/(N-1); z=-HALF+2*HALF*j/(N-1)
    grid.append(round(elev(LAT0 - z/MY, LON0 + x/MX),1))
bad=[k for k,v in enumerate(grid) if v<4200]
for _ in range(50):
  if not bad: break
  nb=[]
  for k in bad:
    i,j=k%N,k//N; vs=[grid[b*N+a] for a,b in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)) if 0<=a<N and 0<=b<N and grid[b*N+a]>=4200]
    if vs: grid[k]=sum(vs)/len(vs)
    else: nb.append(k)
  bad=nb
base=min(grid)
els=json.load(open(f'{D}/osm.json',encoding='utf-8'))['elements']
B=[];R=[];W=[]
for e in els:
  t=e.get('tags',{}); g=e.get('geometry')
  if not g: continue
  pts=[[round(c,1) for c in loc(p['lat'],p['lon'])] for p in g]
  if 'building' in t:
    if len(pts)<4: continue
    B.append(pts[:-1])
  elif 'highway' in t: R.append([t['highway'],pts])
  else: W.append([('area' if t.get('natural')=='water' else 'line'),pts])
json.dump({'half':HALF,'n':N,'grid':[round(v-base,1) for v in grid],'base':base,'b':B,'r':R,'w':W},open(f'{D}/scene.json','w'),separators=(',',':'))
print(base,max(grid),len(B))
