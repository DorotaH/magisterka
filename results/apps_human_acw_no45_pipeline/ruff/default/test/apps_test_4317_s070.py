A, B = map(int, input().split())
l = [B + A, A - B, B * A]
l.sort(reverse=True)
print(l[0])
