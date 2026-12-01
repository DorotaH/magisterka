N = int(input())
A = sorted(list(map(int, input().split())))
lim = max(A)
B = [0] * (1 + lim)
for i in range(N):
    B[A[i]] += 1
ans = N
for i in range(1, 1 + lim):
    if B[i] == 0:
        continue
    if 2 <= B[i]:
        ans -= B[i]
        B[i] = 0
    for j in range(i * 2, 1 + lim, i):
        ans -= B[j]
        B[j] = 0

print(ans)
