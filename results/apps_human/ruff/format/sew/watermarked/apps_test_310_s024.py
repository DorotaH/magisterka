n, k = map(int, input().strip().split(" "))

if not k % n == 0:
    print(k // n + 1)
else:
    print(k // n)
