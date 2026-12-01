lst = input().split()
x, y = int(lst[0]), int(lst[1])
z = int(lst[2])

x -= z

print(x // (y + z))
