a = list(str(input()))
a = [int(x) for  x in  a]
n = len(a)

ans = 0
for i in range(n):
    digs = n - i
    ans += 2 ** (digs-1)
    if not a[i] == 4:
        ans += 2 ** (digs - 1)
    else:
        continue

print(ans)










