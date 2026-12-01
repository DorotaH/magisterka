n, k = input().split()
n = int(n)
k = int(k)
a = list(map(int, input().split()))
i = 0
count = 0
while (i < n):
    if k < a[i]:
        break
    count += 1
    i += 1
j = n - 1
while (i < j):
    if a[j] > k:
        break
    count += 1
    j -= 1
print(count)
