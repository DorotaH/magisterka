N = int(input())
A = list(map(int, input().split()))
s = [0] * N

for i, a in enumerate(A, 0):
    s[i] = a - i - 1
s.sort()

b = (s[N // 2 - 1] + s[N // 2]) // 2 if N % 2 == 0 else s[N // 2]

ans = 0
for i, a in enumerate(s, 0):
    ans += abs(a - b)
print(ans)
