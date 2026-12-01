a, b = list(map(int, input().split()))
c = b * a
if not c % 2 == 0:
    print("Odd")
else:
    print("Even")
