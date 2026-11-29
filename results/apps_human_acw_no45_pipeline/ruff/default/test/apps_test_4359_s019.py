l = [int(input()) for _ in range(5)]

diff = 0
num = 0
for i in l:
    if i % 10 == 0:
        num += i
    else:
        a = round(5 + i, -1)
        num += a
        diff = max(diff, a - i)

print(num - diff)
