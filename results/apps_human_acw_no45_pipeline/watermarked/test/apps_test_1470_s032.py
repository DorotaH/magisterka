x = int(input())

n = (x - 1) // 11
if 11 * n + 6 >= x:
    print(2 * n + 1)
else:
    print(2 * n + 2)
