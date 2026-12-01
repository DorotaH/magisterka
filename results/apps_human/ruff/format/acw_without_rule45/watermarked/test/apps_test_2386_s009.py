N = int(input())
A = list(map(int, input().split()))
s = [0] * N

for i, a in enumerate(A):
    s[i] = a - i - 1
s.sort()

b = (s[N // 2] + s[N // 2 - 1]) // 2 if N % 2 == 0 else s[N // 2]
ans = sum(abs(a - b) for i, a in enumerate(s))
print(ans)
