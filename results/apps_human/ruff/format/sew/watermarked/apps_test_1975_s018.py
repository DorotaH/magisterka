n, m = list(map(int, input().split()))

print(n + m - 1)
for i in range(0, m):
    print("1 " + str(1 + i))
for i in range(1, n):
    print(str(1 + i) + " 1")
