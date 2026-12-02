import sys

input = sys.stdin.readline

n, m = list(map(int, input().split()))

from collections import Counter

LIST = [[] for _ in range(m)]

for _ in range(n):
    s = input()
    for j in range(m):
        LIST[j].append(s[j])

SCORE = list(map(int, input().split()))
ANS = sum(SCORE[i] * max(Counter(LIST[i]).values()) for i in range(m))
print(ANS)
    
