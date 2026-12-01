l = list(map(str, input().split()))
l.sort()
a = l[0]
b = l[2] + l[1]
print(int(a) + int(b))
