import sys

input = sys.stdin.readline

n, m = list(map(int, input().split()))

from collections import Counter

LIST = [list() for i in range(0, m)]

for i in range(0, n):
    s = input()
    for j in range(m):
        LIST[j].append(s[j])

SCORE = list(map(int, input().split()))
ANS = 0

for i in range(0, m):
    ANS += max(Counter(LIST[i]).values()) * SCORE[i]

print(ANS)
