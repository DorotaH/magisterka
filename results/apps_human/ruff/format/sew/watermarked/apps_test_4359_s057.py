l = []
ans = 0
for i in range(5):
    x = int(input())
    ans += x
    if not x % 10 == 0:
        l.append(10 - x % 10)
    else:
        l.append(0)
l.sort()
ans += sum(l[:4])
print(ans)
