from itertools import combinations as C

N = int(input())
d = list(map(int, input().split()))

D = list(C(d, 2))

ans = sum(i[0] * i[1] for i in D)
print(ans)
