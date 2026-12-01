A, B, C = map(int, input().split())
K = int(input())

max_num = max(A, B, C)
if A == max_num:
    print((2**K) * A + B + C)
elif B == max_num:
    print(B * (2**K) + A + C)
else:
    print(C * (2**K) + B + A)
