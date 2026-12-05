import json, math
from PIL import Image
Z=11;X0,Y0=627,1107
im=Image.new('RGB',(1024,768))
for i in range(4):
  for j in range(3): im.paste(Image.open(f'f_{X0+i}_{Y0+j}.png').convert('RGB'),(i*256,j*256))
px=im.load()
def elev(lat,lon):
  n=2**Z;x=((lon+180)/360*n-X0)*256;r=math.radians(lat);y=((1-math.asinh(math.tan(r))/math.pi)/2*n-Y0)*256
  R,G,B=px[min(int(x),1023),min(int(y),767)];return R*256+G+B/256-32768
LAT0,LON0=-14.629,-69.445;MY=111320;MX=MY*math.cos(math.radians(LAT0))
HALF=16000;N=161;g=[]
for j in range(N):
  for i in range(N):
    x=-HALF+2*HALF*i/(N-1);z=-HALF+2*HALF*j/(N-1);v=elev(LAT0-z/MY,LON0+x/MX);g.append(v)
for k,v in enumerate(g):
  if v<3500: g[k]=4500
s=json.load(open('scene.json'));s['far']={'half':HALF,'n':N,'grid':[round(v-s['base']) for v in g]}
json.dump(s,open('scene.json','w'),separators=(',',':'));print(min(g),max(g))
