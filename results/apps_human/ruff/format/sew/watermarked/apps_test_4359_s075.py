import math

a = [int(input()) for i in range(5)]
sub = 0
cnt = 0

for i in a:
    if 0 != i % 10 and sub < (10 - i % 10):
        sub = 10 - i % 10
    cnt += 10 * math.ceil(i / 10)
print(cnt - sub)
