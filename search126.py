import random, sys, time
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
def smooth(x,S):
    for p in S:
        while x%p==0: x//=p
        if x==1: return True
    return x==1
def build(s,M):
    S=primes[:s]; adj=[0]*(M+1)
    for a in range(1,M+1):
        bits=0
        for b in range(1,M+1):
            if b!=a and smooth(a+b,S): bits|=1<<(b-1)
        adj[a]=bits
    return adj
def search(s,M,seconds=12,seed=0):
    adj=build(s,M); rng=random.Random(seed); full=(1<<M)-1
    best=[]
    t0=time.time(); restart=0
    while time.time()-t0<seconds:
        restart+=1
        cand=list(range(1,M+1)); rng.shuffle(cand)
        # bias: sort by a + noise
        if restart%3: cand.sort(key=lambda a:a+rng.random()*M*0.7)
        clique=[]; cmask=0; candmask=full
        for a in cand:
            if candmask>>(a-1)&1:
                clique.append(a); cmask|=1<<(a-1); candmask&=adj[a]
        # local improvement loops
        for round_ in range(300):
            # add any candidate
            candmask=full & ~cmask
            for u in clique: candmask&=adj[u]
            if candmask:
                # add random candidate
                vs=[v for v in range(1,M+1) if candmask>>(v-1)&1]
                v=rng.choice(vs); clique.append(v); cmask|=1<<(v-1); continue
            # 1-for-2 swaps
            byconf={}
            for v in range(1,M+1):
                if cmask>>(v-1)&1: continue
                conf=cmask & ~adj[v]
                if conf and conf & (conf-1)==0:
                    u=conf.bit_length()  # bit u-1 set => bit_length=u
                    byconf.setdefault(u,[]).append(v)
            swapped=False
            items=list(byconf.items()); rng.shuffle(items)
            for u,vs in items:
                rng.shuffle(vs)
                for i in range(len(vs)):
                    for j in range(i+1,len(vs)):
                        if adj[vs[i]]>>(vs[j]-1)&1:
                            clique.remove(u); cmask&=~(1<<(u-1))
                            for v in (vs[i],vs[j]): clique.append(v); cmask|=1<<(v-1)
                            swapped=True; break
                    if swapped: break
                if swapped: break
            if swapped: continue
            # perturbation: drop 1-3, greedy refill; accept if not much worse, limited rounds
            if round_<60:
                k=rng.randint(1,3)
                for u in rng.sample(clique,min(k,len(clique))):
                    clique.remove(u); cmask&=~(1<<(u-1))
                cand=list(range(1,M+1)); rng.shuffle(cand)
                candmask=full & ~cmask
                for u in clique: candmask&=adj[u]
                for v in cand:
                    if candmask>>(v-1)&1:
                        clique.append(v); cmask|=1<<(v-1); candmask&=adj[v]
                continue
            break
        if len(clique)>len(best):
            best=sorted(clique); print(s,M,len(best),best,'restart',restart,flush=True)
    print('FINAL',s,M,len(best),best,'restarts',restart,flush=True)
    return best
for s,M in [(8,400),(9,500),(10,600),(11,700),(12,800),(13,900),(14,1000),(15,1200),(16,1300),(17,1400)]:
    search(s,M,seconds=12,seed=100+s)
