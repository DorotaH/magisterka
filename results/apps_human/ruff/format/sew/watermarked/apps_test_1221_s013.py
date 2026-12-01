n, m = map(int, input().split())
l1 = list(map(int, input().split()))
l2 = list(map(int, input().split()))
ans1 = list()
for i in range(0, n):
    ans = -pow(10, 18) - 1
    for j in range(n):
        if j != i:
            for q in range(0, m):
                if ans < l2[q] * l1[j]:
                    ans = l1[j] * l2[q]
    ans1.append(ans)
print(min(ans1))
