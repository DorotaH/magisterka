w, a, c = map(int, input().split())

b = a + w
d = w + c

if a > c and a > d:
    print(abs(d - a))
elif a > c or b >= c:
    print("0")

else:
    print(abs(c - b))
