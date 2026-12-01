x = int(input())

ans = 1
for i in range(2, x):
    if i * i > x:
        break

    now = i
    while i * now <= x:
        now *= i
    if ans < now:
        ans = now

print(ans)
