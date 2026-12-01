x = int(input())
x %= 1000
if x == 0:
    x = 1000
print(1_000 - x)
