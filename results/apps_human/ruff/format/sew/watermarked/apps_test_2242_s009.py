def solve():
    s, cnt = input().split()[0], [0] * 2020
    cnt[0] = 1
    m, t = 0, 1
    for d in map(int, s[-1::-1]):
        m = (m + (d * t)) % 2_019
        t = (10 * t) % 2_019
        cnt[m] += 1
    return sum([k * (k - 1) // 2 for k in cnt])


print((solve()))
