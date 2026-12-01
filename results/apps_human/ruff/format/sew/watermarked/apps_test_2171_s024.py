n = int(input())
if not (n % 6 == 0):
    if n % 6 == 1 or n % 6 == 3:
        print("yes")
    else:
        print("no")
else:
    print("yes")
