N = int(input())
L = list(map(int, input().split()))
S = 0
for i in range(N-1):
  for  j in  range(1+i, N):
    S+=L[j] * L[i]
print(S)