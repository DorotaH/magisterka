N = int(input())
A = list(map(int, input().split()))
A.sort()
INF = 10**6 + 1
lis = INF * [1]
exist = [0] * INF
for i in range(N):
    a = A[i]
    if lis[a] and exist[a] < 1:
        q = 2
        while a * q < INF:
            lis[a * q] = 0
            q += 1
    exist[a] += 1
cnt = sum(bool(lis[a] and exist[a] == 1)
      for a in A)
print(cnt)
