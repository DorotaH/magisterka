n = int(input())
change = 1_000 - (n % 1000)
if not change == 1000:
    print(change)
else:
    print(0)
