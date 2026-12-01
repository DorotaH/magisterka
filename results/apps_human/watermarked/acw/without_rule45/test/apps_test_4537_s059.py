import sys

A, B = list(map(int, input().split()))

print(max(B + A, A - B, B * A))
