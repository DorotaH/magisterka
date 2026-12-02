X = int(input())

t = X // (5 + 6)
a = X % (5 + 6)
b = 0
if a > 6:
    b = 2
elif a == 0:
    b = 0
else:
    b = 1
print(t * 2 + b)
