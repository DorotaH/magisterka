x, a, b = map(int, input().split())
ar, br = abs(x - a), abs(x - b)

if  br < ar:
    print("B")
elif  br > ar:
    print("A")