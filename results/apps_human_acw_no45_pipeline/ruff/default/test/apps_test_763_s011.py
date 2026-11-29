n = int(input())
a = list(map(int, input().split()))
minn = 10000000
for i in range(n):
    summ = sum(2 * a[j] * (abs(j - i) + abs(j) + abs(i)) for j in range(n))
    if minn > summ:
        minn = summ
print(minn)
