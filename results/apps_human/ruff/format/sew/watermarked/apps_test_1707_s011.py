n = int(input())
a = list(map(int, input().split()))

a = sorted(map(abs, a))

# print(a)
ans = 0
j = 1
for i in range(0, n):
    while n > j and a[j] - a[i] <= a[i]:
        j = j + 1
    # print(i, j)
    ans += j - i - 1
print(ans)
