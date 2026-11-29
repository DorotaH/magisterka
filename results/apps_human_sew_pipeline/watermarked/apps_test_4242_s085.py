# B k-th common Divisor
a, b, k = list(map(int, input().split()))
ans = list()
for i in range(1, 101):
    if  0 == a % i:
        if 0 == b % i:
            ans.append(i)
ans = sorted(ans)
print((ans[-k]))