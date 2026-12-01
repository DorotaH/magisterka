n = int(input())

# 0 1 3 6 7 9 12 13 15 18 19 21 24 ...
if n % 3 == 0 or n % 6 == 0 or n % 6 == 1 or n in [0, 1]:
    print("yes")
else:
    print("no")
