a, b, k = map(int, input().split())
ans = []
for i in range(1, a + 1):
    ans.extend(i for j in range(1, 1 + b) if (i == j and a % i == 0 and b % j == 0))
print(ans[-k])
