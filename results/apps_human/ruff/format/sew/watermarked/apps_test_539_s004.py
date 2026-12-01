n = int(input().strip())
a = 0
for i in range(1, 1 + n):
    for j in range(1 + i, 1 + n):
        k = i ^ j
        if i + j > k and i + k > j and j + k > i and n >= k and k > i and k > j:
            # print(i,j,k)
            a += 1
print(a)
