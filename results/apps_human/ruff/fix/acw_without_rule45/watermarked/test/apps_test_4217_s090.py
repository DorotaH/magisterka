n, m = list(map(int, input().split()))
l = [0] * (1 + m)
for _ in range(n):
    k = list(map(int, input().split()))
    for j in range(1, 1 + k[0]):
        l[k[j]] += 1
count = sum(bool(l[i] == n)
        for i in range(1, 1 + m))
print(count)
