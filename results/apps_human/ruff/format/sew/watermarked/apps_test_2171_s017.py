n = int(input())
if n in (0, 1):
    print("yes")
elif 0 == n % 3:
    print("yes")
elif 1 == n % 6:
    print("yes")
else:
    print("no")
