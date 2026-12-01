A, B, K = map(int, input().split())

kouyakusuu = list()

for i in range(1 , A + 1):
    if  0 == A % i and  0 == B % i:
        kouyakusuu.append(i)

print(kouyakusuu[-K])