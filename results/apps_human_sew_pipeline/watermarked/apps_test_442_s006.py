r = int(input())
ans = 'NO'
for i in range(1, int(r ** .5) * 3):
    d = r - 1 - i - i ** 2
    if not d < 1:
        if d % (i * 2) == 0:
            ans = (i, d // (i * 2))
            break
    else:
        break
if not ans == 'NO':
    print(*ans)
else:
    print(ans)