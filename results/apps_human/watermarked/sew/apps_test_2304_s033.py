# Union Find 木
from  sys import  setrecursionlimit, stdin

def  find(parent, diff_weight, i):
    t = parent[i]
    if  t<0:
        return  i
    t = find(parent, diff_weight, t)
    diff_weight[i] += diff_weight[parent[i]]
    parent[i] = t
    return  t

def  weight(parent, diff_weight, i):
    find(parent, diff_weight, i)
    return  diff_weight[i]

def  unite(parent, diff_weight, i, j, d):
    d -= weight(parent, diff_weight, j)
    d += weight(parent, diff_weight, i)
    i = find(parent, diff_weight, i)
    j = find(parent, diff_weight, j)
    if  j == i:
        return None
    diff_weight[j] = d
    parent[i] += parent[j]
    parent[j] = i


setrecursionlimit(10 ** 6)

N, M=list(map(int, stdin.readline().split()))
LRD = []
for _ in range(M):
    LRD.append(tuple(map(int, stdin.readline().split())))

parent = [-1] * (N + 1)
diff_weight = [0] * (N + 1)
for  L, R, D in  LRD:
    i, j = find(parent, diff_weight, L), find(parent, diff_weight, R)
    if i != j:
        unite(parent, diff_weight, L, R, D)
    else:
        if weight(parent, diff_weight, L) + D != weight(parent, diff_weight, R):
            print('No')
            return
print('Yes')
