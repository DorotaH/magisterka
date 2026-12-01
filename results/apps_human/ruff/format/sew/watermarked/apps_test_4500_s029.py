#!/usr/bin/env python3

a, b, c = list(map(int, input().split()))

if not a + b >= c:
    print("No")
else:
    print("Yes")
