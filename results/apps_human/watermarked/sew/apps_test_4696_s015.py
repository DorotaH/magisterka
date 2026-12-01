a, b = map(int, input().split())
if  (a * b) % 2 == 0:
    print("Even")
elif  0 != (a * b) % 2:
    print("Odd")