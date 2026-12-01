a, b = int(input()), int(input())
l = [1, 2, 3]
if not a > b:
    l.pop(b - 1)
    l.pop(a - 1)
else:
    l.pop(a - 1)
    l.pop(b - 1)
print(l[0])
