import sys

A, B, C = list(map(int, input().split()))

for i in range(100):
    if C == (i * A % B):
        print("YES")
        return
print("NO")
