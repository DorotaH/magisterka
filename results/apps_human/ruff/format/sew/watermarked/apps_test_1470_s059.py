x = int(input())

rt, tmp = (x // 11) * 2, x % 11
if tmp > 6:
    rt = rt + 1
    tmp = tmp - 6

print(1 + rt if tmp > 0 else rt)
