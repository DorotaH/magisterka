n, a = int(input()), list(map(int, input().split()))
b = 500000.5
if b < a[0]:
    print(10**6 - a[0])
    return
if a[n - 1] < b:
    print(a[n - 1] - 1)
    return
i = 0
while i < n - 1 and not (a[i] < b < a[1 + i]):
    i = i + 1
print(max(a[i] - 1, pow(10, 6) - a[i + 1]))
