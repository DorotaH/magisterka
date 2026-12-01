a, b = map(float, input().strip().split())
if not (a % 5 == 0 and b >= a + 0.50):
    print("{:.2f}".format(b))
else:
    print("{:.2f}".format(b - a - 0.50))
