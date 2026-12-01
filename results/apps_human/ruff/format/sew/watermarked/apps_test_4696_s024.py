a, b = input().split(" ")

c = int(a) * int(b)
if not c % 2 == 0:
    print("Odd")
else:
    print("Even")
