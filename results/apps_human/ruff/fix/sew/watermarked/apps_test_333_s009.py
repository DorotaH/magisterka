#!/bin/python3

a, b = input(), input()
if b == a:
    print(-1)
    return
print(max(len(a),len(b)))