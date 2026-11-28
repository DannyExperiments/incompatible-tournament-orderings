"""Draw rotating projections of the two backedge graphs of the same tournament."""
from itertools import combinations
from math import sin, cos, pi
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
P = (0,2,10,3,1,4,6,9,5,7,8)
CLASSES = ((1,0,2),(6,9,5,7,8,10),(4,3))
Q = sum(CLASSES, ())
def original(i,j):
    a,b=sorted((i,j))
    return (b==10 and a>=5) or (b<10 and a<5 and (a-b)%5 in (1,4))
def beats(i,j):
    return (P.index(i)<P.index(j)) != original(i,j)
def edges(order):
    return [(i,j) for i,j in combinations(order,2) if beats(j,i)]
def pose(i,turn,cx):
    a=turn+(i%5)*2*pi/5
    r=0 if i==10 else (105 if i<5 else 87)
    height=78 if i==10 else (0 if i<5 else 50)
    return cx+r*cos(a),231+.40*r*sin(a)-height
def font(n):
    for path in ('DejaVuSans.ttf','/System/Library/Fonts/Supplemental/Arial.ttf'):
        try:return ImageFont.truetype(path,n)
        except OSError:pass
    return ImageFont.load_default()
def frame(k):
    im=Image.new('RGB',(760,361),'#faf8f1')
    d=ImageDraw.Draw(im)
    d.text((23,14),'One tournament, two optimal orders',font=font(26),fill='#143641')
    d.text((24,53),'Lines show exactly the arcs pointing backward in each order.',font=font(17),fill='#465a63')
    for cx,order,title,sub in [(187,P,'Minimize the largest clique','No triangle; four colors required'),(568,Q,'Minimize the colors','Three classes; a triangle remains')]:
        d.text((cx-150,95),title,fill='#143641',font=font(18))
        loc={i:pose(i,2*pi*k/40,cx) for i in P}
        ed=edges(order)
        triangle=next((set(t) for t in combinations(order,3) if all(original_pair in {frozenset(e) for e in ed} for original_pair in map(frozenset,combinations(t,2)))),set())
        for i,j in ed:
            hi={i,j}<=triangle
            d.line((loc[i],loc[j]),fill='#cb502e' if hi else '#849a97',width=4 if hi else 2)
        for i in sorted(P,key=lambda v:loc[v][1]):
            x,y=loc[i]
            c=('#236a65' if order==P else ('#246b68','#a0502e','#69538a')[next(h for h,g in enumerate(CLASSES) if i in g)])
            d.ellipse((x-11,y-11,x+11,y+11),fill=c,outline='white',width=1)
            d.text((x,y),str(i),font=font(12),fill='white',anchor='mm')
        d.text((cx-150,310),sub,fill='#294c50',font=font(16))
    return im
if __name__=='__main__':
    frames=[frame(k) for k in range(40)]
    frames[0].save(HERE/'construction.gif',save_all=True,append_images=frames[1:],duration=120,loop=0,optimize=True)
