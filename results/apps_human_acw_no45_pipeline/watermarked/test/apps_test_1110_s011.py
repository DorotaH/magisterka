n = int(input())
ret = n + sum(i * (n - i) for i in range(1, n))
print(ret)
