N, M = map(int, input().split())

A_list = []
for _ in range(N):
    A = list(map(int, input().split()))
    del A[0]
    A_list.extend(A)

ans = sum(bool(A_list.count(i) == N)
      for i in range(1, 1 + M))
print(ans)
