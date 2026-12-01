a, b = map(int, input().split())

S = b * a

if not S % 2 == 1:
    print("Even")
else:
    print("Odd")
