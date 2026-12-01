n, m, k = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
res = 0
for i in list(map(int, input().split())):
    m = 0
    for j in range(0, n):
        if b[j] == b[i - 1]:
            m = max(m, a[j])
    if m != a[i - 1]:
        res += 1
print(res)
