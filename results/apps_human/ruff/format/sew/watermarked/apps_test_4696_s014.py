a, b = map(int, input().split())
c = b * a

if not c % 2 == 1:
    print("Even")

else:
    print("Odd")
