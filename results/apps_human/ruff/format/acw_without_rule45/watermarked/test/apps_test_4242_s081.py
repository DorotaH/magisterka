A, B, K = map(int, input().split())
l = [i for i in range(1, max(1 + A, B + 1)) if (A % i == 0) and (B % i == 0)]
print(l[-K])
