n = int(input())
if n % 6 == 0 or (3 + n) % 6 == 0 or (5 + n) % 6 == 0:
    print("yes")
else:
    print("no")
