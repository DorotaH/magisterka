A, B = map(int, input().split())

cal = [A + B, A - B, B * A]
cal.sort()
print(cal[-1])
