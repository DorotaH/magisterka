from math import ceil

h, m = list(map(int, input().split()))
H, D, C, N = list(map(int, input().split()))
if 20 <= h:
    print(C * 0.8 * ceil(H / N))
else:
    minutes = 20 * 60 - h * 60 - m
    no_wait = C * ceil(H / N)
    with_wait = C * 0.8 * ceil((H + minutes * D) / N)
    print(min(with_wait, no_wait))
