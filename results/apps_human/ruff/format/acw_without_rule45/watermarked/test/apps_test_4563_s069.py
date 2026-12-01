import math

n = int(input())
ans = list(map(int, input().split()))
if n == 1:
    print((sum(ans)))

else:
    ans1 = [ans]
    for _ in range(n - 1):
        x, y = list(map(int, input().split()))
        p, q = ans1[-1][0], ans1[-1][1]
        p1 = p // x if p % x == 0 else p // x + 1
        q1 = q // y if q % y == 0 else q // y + 1
        pq = max(p1, q1)
        r = [pq * x, pq * y]
        ans1.append(r)

    print((sum(ans1[-1])))
