n = int(input())
a1 = list(map(int, input().split()))
from collections import Counter

a = Counter(a1).most_common()
l = []
for i in range(len(a)):
    if  a[i][1] >= 2:
        for  h in  range(a[i][1]//2):
            l.append(a[i][0])
l.sort()
if len(l) >= 2:
    print(l[-1]*l[-2])
else:
    print(0)