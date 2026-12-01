def f(n):
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


p, y = list(map(int, input().split()))
if not p > 100000:
    for i in range(y, p, -1):
        for j in range(2, p + 1):
            if i % j == 0:
                break
        else:
            print(i)
            break
    else:
        print(-1)
else:
    i = y
    while not f(i):
        if i == p:
            print(-1)
            return
        i -= 1
    print(i)
