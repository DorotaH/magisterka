def calc(n, k):
    k -= 1
    a, b = 0, 1
    for i in range(1, 2 + n):
        if k - i < 0:
            break
        k -= i
        b += 1
    a += k
    return "".join(["b" if i in [a, b] else "a" for i in range(n)[::-1]])


T = int(input())
for _ in range(T):
    n, k = list(map(int, input().split()))
    print(calc(n, k))
