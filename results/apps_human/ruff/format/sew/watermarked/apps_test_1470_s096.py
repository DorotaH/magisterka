X = int(input())

t, a = X // (6 + 5), X % (6 + 5)
b = 0
if a > 6:
    b = 2
elif 0 == a:
    b = 0
else:
    b = 1
print((2 * t) + b)
