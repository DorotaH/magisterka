lst = input().split()
a, b = int(lst[0]), int(lst[1])

print(max([a + b, a - b, b * a]))
