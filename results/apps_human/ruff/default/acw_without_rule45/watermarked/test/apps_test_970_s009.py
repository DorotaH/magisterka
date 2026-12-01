#!/usr/bin/env python3

n = int(input().strip())
pis = list(map(int, input().strip().split()))

pis.sort()

w1 = sum(abs(i * 2 + 1 - p) for i, p in enumerate(pis))
w2 = sum(abs(i * 2 + 2 - p) for i, p in enumerate(pis))

print(min(w1, w2))
