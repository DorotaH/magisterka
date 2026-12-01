n, m, k = map(int, input().split())
kv1, kv2 = map(int, input().split())
kv1 -= 1
kv2 -= 1
p1, p2 = (kv1) // (m * k), (kv2) // (m * k)
kv1 %= m * k
kv2 %= m * k
at1, at2 = kv1 // k, kv2 // k
if not (p1 == p2):
    res = 15 * min(abs(p1 - p2), min(p1, p2) + n - max(p1, p2))
    res += min(10 + at1, at1 * 5)
    res += min(10 + at2, at2 * 5)
    print(res)
else:
    # print(p1, p2, at1, at2)
    print(min(10 + abs(at1 - at2), 5 * abs(at1 - at2)))
