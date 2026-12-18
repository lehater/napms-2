"""Research-only Workbench D2 spike; not an application implementation.

Run: python3 docs/system/research/experiments/workbench-sectorization-spike.py
Operation guards are experimental, and output timings are not capacity promises.
"""

from itertools import product
from time import perf_counter
from random import Random

def common(x,y):
    if x[0]!=y[0]: return None
    b=tuple((max(a,c),min(b,d)) for (a,b),(c,d) in zip(x[1],y[1]))
    return (x[0],b) if all(l<=h for l,h in b) else None

def difference(a,b):
    if b is None: return [a]
    p,x=a; rest=list(x); out=[]
    for i,(l,h) in enumerate(b[1]):
        a0,a1=rest[i]
        if a0<l:
            slab=rest.copy(); slab[i]=(a0,l-1); out.append((p,tuple(slab))); rest[i]=(l,a1)
        if h<a1:
            slab=rest.copy(); slab[i]=(h+1,a1); out.append((p,tuple(slab))); rest[i]=(rest[i][0],h)
    return out

def compare(rows,max_regions=20000,max_checks=2000000):
    out=[]; checks=0; peak=0; t=perf_counter()
    def probe(a,b):
        nonlocal checks
        checks+=1
        if checks>max_checks: raise OverflowError("check-budget")
        return common(a,b)
    def bound(n):
        nonlocal peak
        peak=max(n,peak)
        if n>max_regions: raise OverflowError("region-budget")
    try:
        for id,box in rows:
            pending=[box]; next=[]
            for old,refs in out:
                m=probe(old,box)
                if m is None:
                    next.append((old,refs))
                else:
                    next.extend((v,refs) for v in difference(old,m))
                    next.append((m,refs+(id,)))
                    tmp=[]
                    for v in pending:
                        tmp.extend(difference(v,probe(v,old)))
                        bound(len(next)+len(tmp))
                    pending=tmp
                bound(len(next)+len(pending))
            next.extend((v,(id,)) for v in pending)
            out=next
            bound(len(out))
        return "ok",out,checks,peak,round((perf_counter()-t)*1000,2)
    except OverflowError as e:
        return str(e),None,checks,peak,round((perf_counter()-t)*1000,2)

def cells(box):
    p,ds=box
    return ((p,*xy) for xy in product(*(range(l,h+1) for l,h in ds)))

def verify(rows,result):
    assert result[0]=="ok"
    expected={}
    for id,box in rows:
        for k in cells(box): expected.setdefault(k,set()).add(id)
    visited={}
    for box,ids in result[1]:
        for k in cells(box):
            assert k not in visited
            visited[k]=set(ids)
    assert visited==expected
    return len(expected)

def row(i,x,p=6): return ((("A","B")[i%2],i),(p,tuple(x)))

from bisect import bisect_left
def atoms(rows,shared,max_regions=20000,max_work=2000000):
    t=perf_counter(); cuts={}; out={}; visits=0
    def role(j): return j if not shared or j>=2 else 0
    for _,(p,box) in rows:
        for j,(l,h) in enumerate(box):
            cuts.setdefault((p,role(j)),set()).update((l,h+1))
    cuts={k:sorted(v) for k,v in cuts.items()}
    for id,(p,box) in rows:
        keys=[cuts[(p,role(j))] for j in range(len(box))]
        spans=[range(bisect_left(keys[j],l),bisect_left(keys[j],h+1)) for j,(l,h) in enumerate(box)]
        for idx in product(*spans):
            visits+=1
            if visits>max_work:return "work-budget",None,visits,len(out),round((perf_counter()-t)*1000,2)
            key=(p,idx)
            if key not in out and len(out)>=max_regions:
                return "region-budget",None,visits,len(out),round((perf_counter()-t)*1000,2)
            out.setdefault(key,[]).append(id)
    values=[((p,tuple((cuts[p,role(j)][k],cuts[p,role(j)][k+1]-1) for j,k in enumerate(idx))),refs) for (p,idx),refs in out.items()]
    return "ok",values,visits,len(out),round((perf_counter()-t)*1000,2)

def scoped(rows,max_regions=20000,max_work=2000000):
    t=perf_counter(); out=[]; work=0
    byp={}
    for id,(p,box) in rows: byp.setdefault(p,[]).append((id,box))
    def split(p,active,prefix):
        nonlocal work
        axis=len(prefix)
        if axis==len(active[0][1]):
            if len(out)>=max_regions:raise OverflowError("region-budget")
            out.append(((p,prefix),tuple(id for id,_ in active)));return
        events={}
        # Both endpoints for every input still active in this prefix.
        work+=2*len(active)
        if work>max_work:raise OverflowError("endpoint-budget")
        for id,box in active:
            lo,hi=box[axis]
            events.setdefault(lo,[[],[]])[0].append((id,box))
            events.setdefault(hi+1,[[],[]])[1].append(id)
        cuts=sorted(events); now={}
        for lo,hi in zip(cuts,cuts[1:]):
            enters,leaves=events[lo]
            for id in leaves: del now[id]
            now.update(enters)
            if now:
                work+=len(now)
                if work>max_work:raise OverflowError("active-budget")
                split(p,list(now.items()),prefix+((lo,hi-1),))
    try:
        for p,active in byp.items():split(p,active,())
        return "ok",out,work,len(out),round((perf_counter()-t)*1000,2)
    except OverflowError as e:
        return str(e),None,work,len(out),round((perf_counter()-t)*1000,2)

rng=Random(0x5EED)
points=0
modes={"overlay":compare,"atoms-role":lambda r:atoms(r,False),"atoms-shared-ip":lambda r:atoms(r,True),"atoms-scoped":scoped}
for _ in range(256):
    x=[row(i,[tuple(sorted((rng.randrange(5),rng.randrange(5)))) for _ in range(4)],rng.choice((6,17))) for i in range(1+rng.randrange(12))]
    for m in modes.values():
        verify(x,m(x))
        verify(x,m(x[::-1]))
    points+=len({k for _,box in x for k in cells(box)})
for m in modes.values(): assert verify([],m([]))==0
print("exact oracle:",256,"inputs",512,"orders per variant,",points,"covered cells")
def stripes(k):
    return [row(2*i,[(2*i,2*i),(0,2*k-1),(0,0),(0,0)]) for i in range(k)]+[row(2*i+1,[(0,2*k-1),(2*i,2*i),(0,0),(0,0)]) for i in range(k)]
cross=[row(0,[(0,127),(500,500),(0,0),(0,0)])]+[row(i+1,[(1000+i,1000+i),(2*i,2*i),(0,0),(0,0)]) for i in range(64)]
disjoint=[row(0,[(0,0),(0,127),(0,0),(0,0)])]+[row(i+1,[(1000+i,1000+i),(2*i,2*i),(0,0),(0,0)]) for i in range(64)]
benches=[
 ("sparse128",[row(i,[(2*i,2*i)]*4) for i in range(128)]),
 ("overlap64",[row(i,[(i,i+7),(0,3),(0,1),(i%8,i%8+3)]) for i in range(64)]),
 ("stripes24",stripes(24)),("stripes96",stripes(96)),
 ("cross-role cuts",cross),("unrelated same-axis cuts",disjoint)]
expected_regions = {
    "sparse128": (128, 128, 128, 128),
    "overlap64": (534, 725, 2900, 713),
    "stripes24": (1728, 1728, 1728, 1728),
    "stripes96": (None, None, None, None),
    "cross-role cuts": (65, 65, 192, 65),
    "unrelated same-axis cuts": (65, 192, 192, 65),
}
for name,rows in benches:
 for idx,(name2,m) in enumerate(modes.items()):
    rs=[m(rows) for _ in range(3)];r=rs[0]
    expected = expected_regions[name][idx]
    if expected is None:
        assert r[0] == 'region-budget' and r[1] is None, (name, name2, r[0])
    else:
        assert r[0] == 'ok' and len(r[1]) == expected, (name, name2, r[0])
        verify(rows,r)
    print(name,name2,len(rows),r[0],None if r[1] is None else len(r[1]),r[2],r[3],sorted(a[4] for a in rs))

three_axes=[row(0,[(0,0),(0,31),(0,31),(0,31)])]+[row(i+1,[(100+i,100+i),(2*i,2*i),(2*i,2*i),(2*i,2*i)]) for i in range(16)]
for name,m in modes.items():
 r=m(three_axes)
 if r[1] is not None: verify(three_axes,r)
 print("independent-axis guard",name,len(three_axes),r[0],None if r[1] is None else len(r[1]),r[2],r[3],r[4])

# Two-field protocol-only abstraction and independent protocol scopes.
mixed=[row(0,[(0,2),(0,3)],1),row(1,[(1,3),(1,3)],1),
       row(2,[(0,3),(0,3),(0,2),(0,2)],6),row(3,[(1,1),(0,3),(1,1),(1,1)],6)]
verify(mixed,scoped(mixed))
b= [row(0,[(0,0),(2**32-1,2**32-1),(0,65535),(0,65535)]),
    row(1,[(0,0),(2**32-1,2**32-1),(0,0),(65535,65535)])]
s=scoped(b)
assert s[0]=="ok" and len(s[1])==3 and sum(len(refs)==2 for _,refs in s[1])==1
print("mixed typed dimensions and inclusive address/port boundary witnesses passed; no parser tested")
