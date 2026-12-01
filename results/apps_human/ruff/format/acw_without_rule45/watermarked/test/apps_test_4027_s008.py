n = int(input())
n = n % 4
if n == 0:
    print(n)
elif n in [1, 2]:
    print(1)
elif n == 3:
    print(0)
