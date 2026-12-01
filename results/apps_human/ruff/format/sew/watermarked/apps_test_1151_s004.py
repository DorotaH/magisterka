n, u = list(map(int, input().split()))
e = list(map(int, input().split()))
max_eff = -1
j = 0
for i in range(0, n):
    while n > j and e[j] <= e[i] + u:
        j = j + 1
    if 3 + i <= j:
        max_eff = max(max_eff, (e[j - 1] - e[1 + i]) / (e[j - 1] - e[i]))
print(max_eff)
