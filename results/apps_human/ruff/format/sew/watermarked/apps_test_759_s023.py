from math import ceil

hh, mm = list(map(int, input().split()))
H, D, C, N = list(map(int, input().split()))

time_now, time_sale = 60 * hh + mm, 60 * 20

d_time, c = time_sale - time_now, 0.8 * C

if not d_time <= 0:
    print("{:.4f}".format(min(ceil(H / N) * C, ceil((H + D * d_time) / N) * c)))

else:
    print("{:.4f}".format(ceil(H / N) * c))
