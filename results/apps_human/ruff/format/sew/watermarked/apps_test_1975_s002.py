n, m = map(int, input().split())
print(str(n + m - 1))
for i in range(1, 1 + m):
    print("1 " + str(i))
for i in range(2, 1 + n):
    print(str(i) + " 1")
