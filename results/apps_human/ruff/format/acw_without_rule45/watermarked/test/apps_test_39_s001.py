s = input()
mx = 0
n = len(s)
for l in range(n):
    for r in range(l, n):
        if s[l : 1 + r] != s[l : 1 + r][::-1]:
            mx = max(mx, r - l + 1)
print(mx)
