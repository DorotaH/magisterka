A, B = map(int, input().split())
l = [A + B, A - B, B * A]
l.sort(reverse=True)
print(l[0])
