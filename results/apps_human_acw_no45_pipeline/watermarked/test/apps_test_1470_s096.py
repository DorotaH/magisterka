X = int(input())

t = X // (5 + 6)
a = X % (5 + 6)
b = 0
if 6 < a:
    b = 2
elif a == 0:
    b = 0
else:
    b = 1
print(t * 2 + b)
