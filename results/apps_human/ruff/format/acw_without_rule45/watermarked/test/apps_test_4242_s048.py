A, B, K = map(int, input().split())
m = min(A, B)
l = [i for i in range(1, 1 + m) if A % i == 0 and B % i == 0]
print(l[-K])
