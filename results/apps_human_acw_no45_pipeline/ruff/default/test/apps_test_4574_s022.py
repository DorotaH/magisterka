n = int(input())
A = tuple(map(int, input().split()))
A = sorted(A, reverse=True)
from collections import Counter

CA = Counter(A)

b = 0
for a in A:
    if 2 <= CA[a]:
        CA[a] -= 2
        b = a
        break

c = next((a for a in A if 2 <= CA[a]), 0)
print((b * c))
