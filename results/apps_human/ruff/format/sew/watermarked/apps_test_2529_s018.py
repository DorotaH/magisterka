# cook your dish here
x, y = map(float, input().split())
if x % 5 == 0:
    x = x + 0.5
    if y >= x:
        y = y - x
print("%.2f" % y)
