A, B, K = (int(i) for i in input().split())
m = [i for i in range(100, 0, -1) if (A % i == 0) and (B % i == 0)]
print(m[K - 1])
