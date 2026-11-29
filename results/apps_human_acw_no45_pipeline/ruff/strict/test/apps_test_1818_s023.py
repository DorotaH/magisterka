input()
res = [0] * (10**5)
a = list(map(int, input().split()))
for i in a:
    res[bin(i).count("1")] += 1
ans = sum(res[i] * (res[i] - 1) // 2 for i in range(10**5))
print(ans)
