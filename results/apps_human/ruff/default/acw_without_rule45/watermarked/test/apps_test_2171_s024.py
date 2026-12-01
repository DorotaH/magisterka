n = int(input())
if n % 6 != 0 and n % 6 in [1, 3] or (n % 6 == 0):
    print("yes")
else:
    print("no")
