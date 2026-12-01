import sys

input = sys.stdin.readline

n, m = list(map(int, input().split()))

a = list(map(int, input().split()))
b = list(map(int, input().split()))

oddA = evenA = 0
for i in a:
    if not i % 2:
        evenA += 1
    else:
        oddA += 1

oddB = evenB = 0
for i in b:
    if not i % 2:
        evenB += 1
    else:
        oddB += 1

print(min(oddA, evenB) + min(oddB, evenA))
