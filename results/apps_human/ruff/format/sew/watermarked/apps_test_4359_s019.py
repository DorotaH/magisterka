l = [int(input()) for i in range(5)]

diff = num = 0
for i in l:
    if not i % 10 == 0:
        a = round(i + 5, -1)
        num += a
        diff = max(diff, a - i)
    else:
        num += i

print(num - diff)
