"""Cylinder difference certificate, standard library only. Run without -O."""
from fractions import Fraction as Q
M, D, B, K = 81, 17, 66, 40
H = M // 3
r, q = Q(11, 16), Q(128, 189)
def paths(u, d, k):
    if k == K or u % 3 == 0:
        return
    for i in range(4 if not k else u % 3 - 1, D-d, 2):
        v, rem = divmod((u << (i+1))+1, 3)
        assert not rem and v >= 11
        yield k+1, d+i, v
        yield from paths(v, d+i, k+1)
small = list(paths(1, 0, 0))
assert len(small) == 329
low = sum(Q(1,2**d) for k,d,v in small) + (D-4)*r**(K+1)/2
F = [[int(d==0)]*M for d in range(B)]
A = [0]*B
cost = [r/2]*B
for k in range(1, K+1):
    G = [[max(row[v::H]) for v in range(H)] for row in F]
    def bound(u,d,start):
        return sum(G[d-i][(((u << (i+1))+1)//3)%H] for i in range(start,d+1,2))
    for d in range(D,B):
        A[d] += bound(1,d,4)
        cost[d] = min(cost[d],Q(A[d],2**d)+r**(k+1)/2)
    F = [[bound(u,d,u%3-1) if u%3 else 0 for u in range(M)] for d in range(B)]
mid = sum(cost[D:])
high = 3*r**23/(2*(1-r)) + 9*q**22/(16*(1-q))
total = low + mid + high
print("paths",len(small),"total upper bound",float(total))
assert total < Q(242,1000)

err=total-sum(Q(1,2**d) for k,d,v in small)
assert err<Q(34221,1000000)
for a,b in enumerate([Q(3,4),-1,Q(1,4)]):
    z=[b+sum(Q((a*2**d-v)%3-1,2**d) for k,d,v in small if k<=j) for j in range(1,K+1)]
    lo,hi=[(696,797),(-987,-871),(140,225)][a]
    assert Q(lo,1000)<min(z)-err and max(z)+err<Q(hi,1000)
    assert (min(z)*65536,max(z)*65536)==[(47879,49932),(-62415,-59345),(11435,12483)][a]
    print(a,min(z),max(z),float(min(z)-err),float(max(z)+err))
