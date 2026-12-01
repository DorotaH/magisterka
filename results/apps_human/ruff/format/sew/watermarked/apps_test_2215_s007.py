n, m = list(map(int, input().split()))
a = 1
for i in range(n):
    if not a == 1:
        print("1", end="")
    else:
        print("0", end="")
    a *= -1
