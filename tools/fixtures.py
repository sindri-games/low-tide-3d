"""Bake the Wayfarer's enamel, brass and timber UI and ramp from shapes."""
import math,json
from pathlib import Path
from PIL import Image,ImageDraw
out=Path(__file__).resolve().parents[1]/'textures'
for name,palette in [('brass',['#091c23','#793d23','#f9be60','#fff0aa','#a95426','#082028','#1c4148','#122e34']),('jade',['#082630','#12383b','#5cadaa','#b1f6ce','#2d706c','#133439','#306064','#204346']),('butter',['#291711','#a94519','#ffac39','#fff1a0','#d06d24','#ee9438','#ffc251','#f09e34'])]:
    img=Image.new('RGBA',(240,144))
    d=ImageDraw.Draw(img)
    for i,col in zip([0,3,6,8,10,13,17,20],palette):
        d.rounded_rectangle((i,i,239-i,143-i),max(3,26-i),col)
    for x in (20,219):
        for y in (20,123):
            for r,c in [(10,'#492718'),(8,'#c77a39'),(6,'#ffe698'),(4,'#e69943')]:
                d.ellipse((x-r,y-r,x+r,y+r),c)
            d.line((x-3,y+3,x+3,y-3),'#512c22',3)
    img.save(out/(name+'.png'))
    (out/(name+'.sheet')).write_text(json.dumps(dict(format_version=1,size=[240,144],grid=dict(columns=1,rows=1,names=['panel']),borders={'':[34]*4}))+'\n')
img=Image.new('RGBA',(196,104))
d=ImageDraw.Draw(img)
d.rounded_rectangle((0,0,195,103),6,'#29232a')
for x in range(5,190,19):
    d.rectangle((x,6,x+16,98),'#9c502c')
    d.rectangle((x,9,x+14,94),'#cb8244')
    d.line((x,8,x,95),'#fad290',2)
    for y in [20,83]:
        d.ellipse((x+4,y-3,x+10,y+3),'#5e3827')
for y in [4,90]:
    d.rectangle((1,y,194,y+8),'#32404a')
    d.line((1,y,194,y),'#9cc6bc',2)
    for x in range(9,190,18):
        d.rectangle((x,y+2,x+6,y+6),'#ffcb61')
for x in [61,98]:
    d.line((x,31,x+21,52,x,73),'#7f3821',12)
    d.line((x,30,x+21,51,x,72),'#ffe99a',7)
img.save(out/'gangway.png')
img=Image.new('RGBA',(192,192))
d=ImageDraw.Draw(img)
for r,c in [(95,'#0d222c'),(89,'#f5b656'),(84,'#773916'),(81,'#ffd887'),(77,'#0c2934'),(60,'#266063'),(57,'#143847')]:
    d.ellipse((96-r,96-r,96+r,96+r),c)
def pt(i,r):return (96+math.sin(i*math.pi/24)*r,96-math.cos(i*math.pi/24)*r)
for i in range(48):
    d.line((*pt(i,62 if i%3 else 55),*pt(i,71)),'#f4cc84',3)
for i in range(0,48,12):
    d.polygon((pt(i,68),pt(i-12,18),pt(i+24,0)), '#ff8648' if not i else '#fff3c6')
    d.polygon((pt(i,68),pt(i+12,18),pt(i+24,0)), '#b84729' if not i else '#c49247')
d.ellipse((86,86,106,106),'#382421','#efc567',4)
img.save(out/'compass.png')
