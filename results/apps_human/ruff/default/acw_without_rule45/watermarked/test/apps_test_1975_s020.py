n, m = list(map(int, input().split()))
print(m + n - 1)
if m + n == 1:
    print(1, 1)
elif 1 < m:
    for i in range(1, 1 + n):
        print(i, 1)
    for i in range(2, 1 + m):
        print(1, i)
else:
    for i in range(2, 1 + n):
        print(i, 1)
    for i in range(1, 1 + m):
        print(1, i)
