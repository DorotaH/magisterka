n = int(input())
a = list(map(int, input().split()))
min_en = 10000000000
for i in range(n):
    x, en = i, 0
    for  j in  range(n):
        en+=2 * (abs(j - x) + abs(j) + abs(x))*a[j]
    min_en = min(min_en, en)
print(min_en)