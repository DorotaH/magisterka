intput = lambda: [int(i) for i in input().split()]
# Write your code here
n = int(input())
l = sorted([intput() for i in range(n)])
i = res = 0
while i < n:
    k = l[i][1]
    while i < n and l[i][0] <= k:
        i += 1
        if i < n and l[i][1] < k:
            k = l[i][1]
    res += 1
print(res)
