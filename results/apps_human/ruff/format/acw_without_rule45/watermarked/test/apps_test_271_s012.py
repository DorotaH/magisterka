a = int(input())
if 5 < a % 10:
    print(a - (a % 10) + 10)
else:
    print(a - (a % 10))
