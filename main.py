import os
I=os.getenv('MAKEFUN_INPUT_DIR') or os.getenv('INPUT_DIR') or '/input'
O=os.getenv('MAKEFUN_OUTPUT_DIR') or os.getenv('OUTPUT_DIR') or '/output'
def rot(p,ax,s):
    x,y,z=p
    if ax=='y': return (-z,y,x) if s<0 else (z,y,-x)
    if ax=='x': return (x,z,-y) if s<0 else (x,-z,y)
    return (y,-x,z) if s<0 else (-y,x,z)
ST=[]
for x in (-1,1):
 for y in (-1,1):
  for z in (-1,1):
   for ax in ('x','y','z'):
    n={'x':(1 if x>0 else -1,0,0),'y':(0,1 if y>0 else -1,0),'z':(0,0,1 if z>0 else -1)}[ax]
    ST.append(((x,y,z),n))
IDX={s:i for i,s in enumerate(ST)}
FC={(0,1,0):0,(0,-1,0):1,(1,0,0):2,(-1,0,0):3,(0,0,1):4,(0,0,-1):5}
SOLVED=tuple(FC[n] for _,n in ST)
def perm(ax,layer,s):
    p=list(range(len(ST)))
    for i,(pos,n) in enumerate(ST):
        if pos[{'x':0,'y':1,'z':2}[ax]]==layer: p[i]=IDX[(rot(pos,ax,s),rot(n,ax,s))]
    return p
MV=[]
for nm,ax in (('U','y'),('R','x'),('F','z')):
    p=perm(ax,1,-1); MV.append(p)
    inv=[0]*len(p)
    for i,pi in enumerate(p): inv[pi]=i
    MV.append(inv); MV.append([p[p[i]] for i in range(len(p))])
def apply(st,p):
    ns=[0]*24
    for i,pi in enumerate(p): ns[pi]=st[i]
    return tuple(ns)
MD={'U':MV[0],"U'":MV[1],'U2':MV[2],'R':MV[3],"R'":MV[4],'R2':MV[5],'F':MV[6],"F'":MV[7],'F2':MV[8]}
def bfs4(start):
    seen={start:0}; frontier=[start]
    for d in range(1,5):
        nxt=[]
        for s in frontier:
            for p in MV:
                ns=apply(s,p)
                if ns not in seen: seen[ns]=d; nxt.append(ns)
        frontier=nxt
        if not frontier: break
    return seen
os.makedirs(O,exist_ok=True)
D2=bfs4(SOLVED)
for f in sorted(os.listdir(I)):
    if not f.endswith('.in'): continue
    lines=open(I+'/'+f).read().splitlines()
    out=[]
    for ln in lines[1:]:
        if not ln.strip(): continue
        parts=ln.split()
        st=SOLVED
        for t in parts[1:]: st=apply(st,MD[t])
        if st==SOLVED: out.append('0'); continue
        d1=bfs4(st)
        best=min((d1[s]+D2[s] for s in d1.keys() & D2.keys()), default=-1)
        out.append(str(best))
    open(O+'/'+f[:-3]+'.out','w').write('\n'.join(out)+'\n')
