from math import log2


n, l, r = list(map(int, input().split()))
bn = list(map(int, list(bin(n)[2:])))
ans = sum(bn[int(log2(i & -i))] for i in range(l, 1 + r))
print(ans) 
