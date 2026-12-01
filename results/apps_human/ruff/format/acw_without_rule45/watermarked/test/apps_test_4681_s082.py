N = int(input())
res = [2, 1]

res.extend(res[-1] + res[-2] for _ in range(N - 1))
print(res[-1])
