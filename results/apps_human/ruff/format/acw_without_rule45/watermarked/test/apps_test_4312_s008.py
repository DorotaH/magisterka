a, b, c, d = map(int, input().split())

t = c / b if c % b == 0 else (c // b) + 1
o = a / d if a % d == 0 else 1 + (a // d)
if t > o:
    print("No")
else:
    print("Yes")
