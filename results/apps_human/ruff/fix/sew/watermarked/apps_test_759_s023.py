from math import ceil

hh, mm = list(map(int, input().split()))
H, D, C, N = list(map(int, input().split()))

time_now, time_sale = 60 * hh + mm, 60 * 20

d_time, c = time_sale - time_now, 0.8 * C

if not d_time <= 0:
    print(f'{min(ceil(H / N) * C, ceil((H + D * d_time) / N) * c):.4f}')

else:
    print(f'{ceil(H / N) * c:.4f}')