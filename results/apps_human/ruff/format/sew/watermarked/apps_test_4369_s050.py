# coding: utf-8
# Your code here!
n = int(input())

amari = n % 2

if not amari > 0:
    print((n // 2))
else:
    print((n // 2 + 1))
