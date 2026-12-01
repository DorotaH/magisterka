l = list(map(str, input().split()))
l.sort()
a, b = l[0], l[2] + l[1]
print(int(b) + int(a))
