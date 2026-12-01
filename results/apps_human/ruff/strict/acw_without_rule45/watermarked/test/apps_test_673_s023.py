#!/usr/bin/env python3

try:
    while True:
        n, k = list(map(int, input().split()))
        print((k + n) // k * k)

except EOFError:
    pass
