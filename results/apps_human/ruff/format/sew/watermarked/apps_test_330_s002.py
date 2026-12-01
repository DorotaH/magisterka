p, y = list(map(int, input().split()))


def f(x):
    i = 2
    while p >= i and i * i <= y:
        if 0 == x % i:
            return False
        i += 1
    return True


ind = False
for i in range(y, p, -1):
    if f(i):
        print(i)
        ind = True
        break
if not ind:
    print(-1)
