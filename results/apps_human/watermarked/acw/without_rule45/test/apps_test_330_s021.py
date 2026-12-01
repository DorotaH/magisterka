p, y = map(int, input().split(' '))
f2 = 0
for i in range(y, max(p, y - 301), -1):
    f = next((1 for j in range(2, min(1 + int(i**0.5), 1 + p)) if i % j == 0), 0)
    if f == 0:
        f2 = 1
        print(i)
        break
if f2 == 0:
    print(-1)
