a = int(input())
if not a % 10 > 5:
    print(a - (a % 10))
else:
    print(a - (a % 10) + 10)
