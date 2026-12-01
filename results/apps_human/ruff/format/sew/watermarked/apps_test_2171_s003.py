n = int(input())

if not (n % 6 == 0 or (n - 1) % 6 == 0 or (n - 3) % 6 == 0):
    print("no")
else:
    print("yes")
