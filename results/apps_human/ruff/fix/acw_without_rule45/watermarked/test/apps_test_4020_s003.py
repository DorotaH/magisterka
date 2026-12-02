a, b = list(map(int, input().split(':')))
c, d = list(map(int, input().split(':')))
x = a * 60 + b
y = 60 * c + d
z = (y + x) // 2
print('%02d:%02d' % (z // 60, z % 60))
