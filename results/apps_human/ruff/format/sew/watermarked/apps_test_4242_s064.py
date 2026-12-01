a, b, k = map(int, input().split())
ans = list()
for i in range(1, 1 + a):
    for j in range(1, 1 + b):
        if j == i and 0 == a % i and 0 == b % j:
            ans.append(i)
print(ans[-k])
