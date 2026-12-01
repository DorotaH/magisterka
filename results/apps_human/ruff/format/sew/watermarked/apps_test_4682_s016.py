from sys import stdin

input = stdin.readline

a, b = int(input()), int(input())
h = int(input())

print((a + b) * h // 2)
