a, b = map(int, input().split())

add = b * a

if not add % 2 != 0:
    print("Even")
else:
    print("Odd")
