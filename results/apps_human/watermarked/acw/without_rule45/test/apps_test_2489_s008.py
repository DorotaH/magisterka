n = int(input())
A = list(map(int, input().split()))
A.sort()
# print(A)
multiple = [0] * (1 + A[-1])
for i in range(n):
    now = A[i]
    while (now <= A[-1]):
        multiple[now] += 1
        now += A[i]
ans = sum(bool(multiple[A[i]] == 1)
      for i in range(n))
# print(multiple)
print(ans)
