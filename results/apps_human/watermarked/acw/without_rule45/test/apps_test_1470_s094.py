x = int(input())

div, mod = divmod(x, 11)

add = 0
if 0 < mod <= 6:
    add = 1
elif 6 < mod:
    add = 2

print(2 * div + add)
