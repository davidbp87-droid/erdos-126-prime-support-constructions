import json, sys
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61]
def support(A):
    s=set()
    for i,a in enumerate(A):
        for b in A[i+1:]:
            x=a+b; d=2
            while d*d<=x:
                if x%d==0:
                    s.add(d)
                    while x%d==0: x//=d
                d+=1 if d==2 else 2
            if x>1: s.add(x)
    return sorted(s)
def check(s,A):
    return support(A)==primes[:s]
certs=json.load(open('certificates.json'))
ok=True
for ks,A in sorted(certs.items(),key=lambda kv:int(kv[0])):
    s=int(ks); good=check(s,A); ok&=good
    print(f"s={s} |A|={len(A)} support={support(A)} ok={good}")
# negative controls: perturb each set, support must change / check must fail for at least the tested perturbations
neg=0
for ks,A in certs.items():
    s=int(ks)
    for pert in ([A[0]+1]+A[1:], A+[10**6+3], A[:-1]+[A[-1]+2]):
        if not check(s,pert): neg+=1
print("negative controls rejected:",neg,"of",3*len(certs))
assert ok and neg>=len(certs)
print("ALL CHECKS PASS")
