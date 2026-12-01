x = int(input())
if x in (0, 1):
    print("yes")
elif 0 == x % 3:
    print("yes")
elif 0 == x % 6:
    print("yes")
elif 1 == x % 6:
    print("yes")
else:
    print("no")
