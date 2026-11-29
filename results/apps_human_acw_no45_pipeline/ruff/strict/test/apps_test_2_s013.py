a = int(input())
b = a
nr = 1
while b > 9:
    nr *= 10
    b /= 10
print(int(1 + b) * int(nr) - int(a))
