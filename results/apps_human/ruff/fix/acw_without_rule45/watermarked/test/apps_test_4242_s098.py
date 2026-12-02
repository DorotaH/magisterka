A, B, K = map(int, input().split())

kouyakusuu = [i for i in range(1 , 1 + A) if A % i == 0 and B % i == 0]
print(kouyakusuu[-K])
