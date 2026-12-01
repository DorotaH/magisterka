n = int(input())
a = list(map(int, input().split()))
minn = 10_000_000
for i in range(0, n):
    summ = 0
    for j in range(0, n):
        summ += 2 * a[j] * (abs(j) + abs(j - i) + abs(i))
    if summ < minn:
        minn = summ
print(minn)
