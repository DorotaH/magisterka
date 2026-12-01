# 整数A,B AもBも割れる整数でK番目に大きいもの

A, B, K = map(int, input().split())

warerukazu = list()

for i in range(1, 101):
    if 0 == A % i and 0 == B % i:
        warerukazu.append(i)

print(warerukazu[-K])
