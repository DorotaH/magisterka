n, m = list(map(int, input().split()))
s = input()
t = input()

ans = list(range(1, 1 + n))
for i in range(m - n + 1):
    pos = [1 + j for j in range(n) if s[j] != t[i + j]]
    if len(pos) < len(ans):
        ans = pos

print(len(ans))
print(' '.join(map(str, ans)))
