n = int(input())
f = []
ans = 1
f.extend((1, 2))
while f[ans] < n:
    f.append(f[ans - 1] + f[ans])
    ans += 1
if f[ans] == n:
    print(ans)
else:
    print(ans - 1)
