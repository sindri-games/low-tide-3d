"""Bake original seamless, grainy seabed tiles with eroded shell fragments."""
import json, random, math
from pathlib import Path
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[1]/'textures'
grid=json.loads((ROOT/'terrain.sheet').read_text())['grid']
N=64
img=Image.new('RGB',(6*N,13*N))
colors=dict(salt='ccb28f',crust='c9b28d',sand='cfa877',mud='937767',reef='b99078',kelp='c7af8b',rock='877d73',grass='c9b28d',leaves='c9b28d',trunk='75523a',dirt='946745',brine='197988')
for i,name in enumerate(grid['names']):
    kind,n=name.split('-')
    rng=random.Random(i*932)
    r=rng.random
    base=bytes.fromhex(colors[kind])
    def shade(a):
        return tuple(max(0,min(255,round(j+a))) for j in base)
    t=Image.new('RGB',(N,N))
    d=ImageDraw.Draw(t)
    for y in range(N):
        for x in range(N):
            v=math.sin(x*.19+y*.12)*math.sin(y*.22-x*.16)
            amp=math.sin(math.pi*x/N)*math.sin(math.pi*y/N)
            z=rng.gauss(0,4.2)+amp*(6*v+4*math.sin(i+y*.36+x*.12))
            d.point((x,y),fill=shade(z))
    for j in range(36):
        x,y=r()*N,r()*N
        a=r()*2+.4
        d.ellipse((x-a,y,x+a,y+a*.55),shade(r()*34-18))
    if kind in ('grass','kelp','leaves'):
        for j in range(dict(grass=25,kelp=3,leaves=41)[kind]):
            x,y=6+r()*(N-12),6+r()*(N-12)
            for k in range(6):
                a=r()*6.28
                b=r()*7+2
                q=(x+b*math.cos(a),y+b*math.sin(a))
                c=rng.choice(['#849457','#9aaa5a','#7a8c55','#bfb261']) if kind!='kelp' else rng.choice(['#977f52','#aca264','#a38d62'])
                d.line((x+1,y+2,q[0]+1,q[1]+2),shade(-30),3)
                d.line((x,y,*q),c,3)
                d.line((x,y-1,*q),shade(24))
    elif kind=='brine':
        for j in range(7):
            x,y=r()*N,r()*N
            d.arc((x-10,y-2,x+10,y+2),10,140,shade(r()*60))
    else:
        for j in range(2+int(n)%3):
            x,y=r()*50+7,r()*50+7
            a=r()*2+1
            if kind=='rock':a*=3
            d.ellipse((x-a,y,x+a+1,y+a*1.4),shade(-38))
            d.ellipse((x-a,y-1,x+a,y+a*.8),shade(25))
            d.line((x-a,y-1,x,y-2),shade(51))
        if kind in ('reef','crust','salt') and n in ('2','5','7'):
            x,y=r()*40+12,r()*40+12
            d.ellipse((x-4,y-2,x+6,y+5),shade(-36))
            for j in range(7):
                d.line((x,y+3,x+5*math.cos(j*.5),y-5*math.sin(j*.5)),['#fff0cd','#e2ac81'][j%2],2)
    img.paste(t,(i%6*N,i//6*N))
img.save(ROOT/'seabed.png')
(ROOT/'seabed.sheet').write_text((ROOT/'terrain.sheet').read_text())
