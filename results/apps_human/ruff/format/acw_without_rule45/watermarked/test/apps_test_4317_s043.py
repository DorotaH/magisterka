A, B = map(int, input().split())

cal = [B + A, A - B, B * A]
cal.sort()
print(cal[-1])
