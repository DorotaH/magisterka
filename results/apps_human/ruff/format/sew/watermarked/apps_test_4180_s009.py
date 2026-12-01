n = int(input())
a = 1_000 - (n % 1000)
if not a == 1000:
    print(a)
else:
    print(0)
