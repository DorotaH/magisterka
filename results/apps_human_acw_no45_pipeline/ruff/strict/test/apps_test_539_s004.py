n = int(input().strip())
a = 0
for i in range(1, 1 + n):
    for j in range(i + 1, 1 + n):
        k = i ^ j
        if i + j > k and i + k > j and k + j > i and k <= n and i < k and k > j:
            # print(i,j,k)
            a += 1
print(a)
