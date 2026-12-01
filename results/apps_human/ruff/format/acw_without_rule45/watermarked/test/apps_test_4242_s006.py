A, B, K = map(int, input().split())

c = min(A, B)
count = [i for i in range(1, 1 + c) if (A % i == 0) and (B % i == 0)]
print(count[-K])
