# -*-coding:utf-8 -*-

n, m = map(int, input().split())

ls = list(map(int, input().split()))

cnt = 0

L = 0
R = n - 1

while n > L and m >= ls[L]:
    L = L + 1
    cnt = cnt + 1

while R > L and m >= ls[R]:
    R = R - 1
    cnt = cnt + 1

print(cnt)
