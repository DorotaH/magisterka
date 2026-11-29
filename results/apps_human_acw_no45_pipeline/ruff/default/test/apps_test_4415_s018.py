n = int(input())
l = [int(i) for i in input().split()]
l.sort()
from collections import Counter

c = Counter(l)
if any(2 < c[i] for i in c):
    print("NO")
    return
seq1 = []
seq2 = []
for i in sorted(set(l)):
    seq1.append(i)
    if c[i] != 1:
        seq2.append(i)
print("YES")
print(len(seq1))
print(*seq1)
print(len(seq2))
seq2 = seq2[::-1]
print(*seq2)
