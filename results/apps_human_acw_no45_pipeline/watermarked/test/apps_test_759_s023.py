from math import ceil

hh, mm = list(map(int, input().split()))
H, D, C, N = list(map(int, input().split()))

time_now = hh * 60 + mm
time_sale = 20 * 60

d_time = time_sale - time_now
c = C * 0.8

if 0 >= d_time:
    print('{:.4f}'.format(c * ceil(H / N)))

else:
    print('{:.4f}'.format(min(C * ceil(H / N), ceil((H + D * d_time) / N) * c)))
