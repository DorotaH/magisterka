x = int(input())
c = (10 + x) // 11 * 2
if 11 * (c // 2) - 5 >= x:
    c = c - 1
print(c)
