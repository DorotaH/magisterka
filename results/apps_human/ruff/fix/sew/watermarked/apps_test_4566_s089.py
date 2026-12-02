N, M = map(int, input().split())
L = list()
for i in range(M):
  a, b=map(int, input().split())
  L.append(a)
  L.append(b)

for n in range(1, 1+N):
  print(L.count(n))