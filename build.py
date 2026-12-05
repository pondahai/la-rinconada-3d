# Builds the playable single-file index.html (works offline): template + scene data + embedded three.js
import base64
t=open('template.html',encoding='utf-8').read()
d=open('data/scene.json',encoding='utf-8').read()
three=open('vendor/three.module.js','rb').read()
url='data:text/javascript;base64,'+base64.b64encode(three).decode()
cdn='https://unpkg.com/three@0.160.0/build/three.module.js'
assert cdn in t
open('index.html','w',encoding='utf-8').write(t.replace(cdn,url).replace('/*DATA*/null',d))
print('index.html built')
