n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
i = 1
while i < k:
    k -= i
    i += 1
print(a[k - 1])
