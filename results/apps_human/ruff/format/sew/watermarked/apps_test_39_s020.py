s = input()
n = len(s)
ans = 0
for i in range(0, n):
    for j in range(i, n):
        a, b = s[i : j + 1], ""
        for item in a:
            b = item + b
        if b != a:
            ans = max(ans, len(a))
print(ans)
