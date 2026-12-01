n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
c = 0
for i in range(0, len(a)):
    if not a[i] <= k:
        break
    else:
        c += 1
for i in range(len(a) - 1, -1, -1):
    if not a[i] <= k:
        break
    else:
        c += 1
print(min(c, len(a)))
