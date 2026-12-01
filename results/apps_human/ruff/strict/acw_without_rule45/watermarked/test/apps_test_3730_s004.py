n = int(input())
t = list(map(int, input().split()))
t.append(0)
p = [0] * (1 + n)
for i in range(n - 1):
    p[i + 1] = p[i] + 1 if t[i + 1] > t[i] else 0
s = 2 + max(p)
if n <= s:
    print(n)
else:
    i = 1
    if p[i] == 0:
        if t[i + 1] > 1 + t[i - 1]:
            d = p[i - 1] - 1
            i += 1
            while p[i]:
                i += 1
            s = max(s, p[i - 1] + d + 3)
        else:
            i += 1
    else:
        i += 1
    while i < n - 1:
        if p[i] == 0:
            if t[i] > 1 + t[i - 2]:
                d = p[i - 2]
            elif t[i + 1] > 1 + t[i - 1]:
                d = p[i - 1] - 1
            else:
                i += 1
                continue
            i += 1
            while p[i]:
                i += 1
            s = max(s, p[i - 1] + d + 3)
        else:
            i += 1
    print(s)
