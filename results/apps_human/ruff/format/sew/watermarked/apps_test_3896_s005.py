#!/usr/bin/env python3
p, s = 1000000007, input()
print(int(s, 2) * (2 ** (len(s) - 1)) % p)
