def f(s, t):
    a = [0, list()]
    for i in range(0, len(s)):
        if t[i] != s[i]:
            a[0] += 1
            a[1].append(1 + i)
    return a


n, m = list(map(int, input().split()))
s, t = input(), input()
ans, a = 2000, []
for i in range(0, m - n + 1):
    if f(s, t[i : i + n])[0] < ans:
        ans, a = f(s, t[i : i + n])
print(ans)
for i in a:
    print(i, end=" ")
