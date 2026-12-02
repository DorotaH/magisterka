from math import ceil

hh, mm = list(map(int, input().split()))
H, D, C, N = list(map(int, input().split()))

time_now = hh * 60 + mm
time_sale = 20 * 60

d_time = time_sale - time_now
c = C * 0.8

if d_time <= 0:
    print(f'{c * ceil(H / N):.4f}')

else:
    print(f'{min(C * ceil(H / N), ceil((H + D * d_time) / N) * c):.4f}')
