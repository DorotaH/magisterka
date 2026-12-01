try:
    a, b = map(float, input().strip().split())
    if a % 5 == 0 and b >= 0.50 + a:
        print("{:.2f}".format(b - a - 0.50))
    else:
        print("{:.2f}".format(b))
except:
    pass
