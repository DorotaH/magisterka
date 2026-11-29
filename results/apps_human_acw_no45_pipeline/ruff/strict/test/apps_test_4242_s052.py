A, B, K = map(int, input().split())

L = [i for i in range(1, 101) if A % i == 0 and B % i == 0]
print(L[-K])
