# -*- coding: utf-8 -*-
"""
YL 2 B. K6nelogi
"""

n, m, k = list(map(int, input().split()))
too = dict()
chat = dict()
chat2 = dict()
for i in range(n):
    too[i] = 0
for i in range(m):
    chat2[i] = 0  # Korda postitati
for i in range(n):
    chat[i] = list(map(int, input().split()))  # info inimese kohta
for _ in range(k):
    x, y = list(map(int, input().split()))
    chat2[y - 1] += 1
    too[x - 1] -= 1

out = []
for i in range(n):
    t2 = sum(chat2[e] for e in range(m) if chat[i][e])
    t = t2 + too[i]
    out.append(str(t))
print(" ".join(out))
