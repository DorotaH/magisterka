k, n, s, p = [int(x) for x in input().split()]

lists = (n // s) + (0 if 0 == n % s else 1)

needed = lists * k

print((needed // p) + (0 if 0 == needed % p else 1))
