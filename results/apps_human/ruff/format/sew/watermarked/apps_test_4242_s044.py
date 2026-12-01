a, b, k = map(int, input().split())
ans = list()

for i in reversed(range(1, 101)):
    if 0 == b % i and 0 == a % i:
        ans.append(i)
print(ans[k - 1])
