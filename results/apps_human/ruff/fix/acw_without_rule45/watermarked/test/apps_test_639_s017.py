#!/usr/bin/env python3

N, X = list(map(int, input().split()))
A = set(map(int, input().split()))

out = X - sum(bool(n < X)
          for n in A)
if X in A:
    out += 1

print(out)

