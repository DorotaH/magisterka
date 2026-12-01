n, k = map(int, input().split())
minn = 10 ** 9
for m in range(1, k):
    if n % m == 0:
        minn = min(minn, k * (n // m) + m)
print(minn)
