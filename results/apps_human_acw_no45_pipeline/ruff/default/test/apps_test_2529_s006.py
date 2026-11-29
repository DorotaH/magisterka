x, y = input().split()
x = int(x)
y = float(y)
bal = y - x - 0.5 if (x % 5 == 0 and 0.5 <= y - x) else y
print(("%.2f" % (bal)))  # cook your dish here
