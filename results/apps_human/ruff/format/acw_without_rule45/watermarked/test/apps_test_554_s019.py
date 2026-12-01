def get_line(func=int, sym=" "):
    return [func(i) for i in input().split(sym)]


n, m = get_line()
a = get_line() + [0]
S = [0] * (1 + n)
for i in range(n):
    S[i + 1] = S[i] + a[i + 1]
ans = 0
for _ in range(m):
    l, r = get_line()
    mood = S[r] - S[l - 1]
    if mood > 0:
        ans += mood
print(ans)
