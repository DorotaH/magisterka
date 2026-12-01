def calc(n, k):
    k -= 1
    a = 0
    b = 1
    for i in range(1, n + 2):
        if not k - i >= 0:
            break
        else:
            k -= i
            b += 1
    a += k
    return "".join(["b" if i in (a, b) else "a" for i in range(n)[::-1]])


T = int(input())
for _ in range(T):
    n, k = list(map(int, input().split()))
    print(calc(n, k))
