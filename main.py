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
# Pre-zipped (source_index, dest_index) pairs: avoids enumerate() per apply.
PAIRS=[tuple(enumerate(p)) for p in MV]
def apply(st,pairs):
    ns=[0]*24
    for i,pi in pairs: ns[pi]=st[i]
    return tuple(ns)
MD={'U':PAIRS[0],"U'":PAIRS[1],'U2':PAIRS[2],'R':PAIRS[3],"R'":PAIRS[4],'R2':PAIRS[5],'F':PAIRS[6],"F'":PAIRS[7],'F2':PAIRS[8]}
# Moves grouped by "previous axis to skip": -1 (start) allows all 9 moves,
# 0/1/2 allow the other two axes' 6 moves (same-axis skip).
_BY_AXIS=[[(p, k//3) for k,p in enumerate(PAIRS)]]+[[(p, k//3) for k,p in enumerate(PAIRS) if k//3!=ax] for ax in (0,1,2)]
def bfs(start,depth):
    seen={start:0}
    groups={-1:[start]}
    for d in range(1,depth+1):
        nxt={}
        for ax,states in groups.items():
            for p,mx in _BY_AXIS[ax+1]:
                lst=nxt.get(mx)
                for s in states:
                    ns=apply(s,p)
                    if ns not in seen:
                        seen[ns]=d
                        if lst is None: lst=nxt[mx]=[ns]
                        else: lst.append(ns)
        groups=nxt
        if not groups: break
    return seen
# Cycle-87 speed fix: scrambles are at most 7 moves, so the optimum is
# at most 7 and a path of length <=7 always crosses the solved-side
# depth-4 ball after at most 3 moves from the scrambled state. Build
# the solved-side depth-4 table once per run (3,038 states) instead of
# re-expanding depth 4 from both sides for every scramble, and memoize
# answers per distinct state (hidden batches repeat states).
D5=bfs(SOLVED,5)
ANSWER={}
def optimal(st):
    if st in ANSWER: return ANSWER[st]
    if st in D5: ANSWER[st]=D5[st]; return D5[st]
    d2=bfs(st,2)
    best=min((d+D5[s] for s,d in d2.items() if s in D5), default=-1)
    ANSWER[st]=best; return best
os.makedirs(O,exist_ok=True)
for f in sorted(os.listdir(I)):
    if not f.endswith('.in'): continue
    lines=open(I+'/'+f).read().splitlines()
    out=[]
    for ln in lines[1:]:
        if not ln.strip(): continue
        parts=ln.split()
        st=SOLVED
        for t in parts[1:]: st=apply(st,MD[t])
        out.append(str(optimal(st)))
    open(O+'/'+f[:-3]+'.out','w').write('\n'.join(out)+'\n')
