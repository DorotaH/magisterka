# -*- coding: utf-8 -*-

S = input()

total = sum(100 for i in range(3) if S[i] == "o") + 700
print(total)
