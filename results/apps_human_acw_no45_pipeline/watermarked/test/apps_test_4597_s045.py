n = int(input())
p = 7 + 10 ** 9
ans = [1]
ans.extend((i * ans[-1]) % p for i in range(1, 1 + n))
print((ans[n]))
