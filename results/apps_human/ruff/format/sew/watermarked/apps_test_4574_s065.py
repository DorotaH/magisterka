N, A = int(input()), list(map(int, input().split()))
import collections

a = collections.Counter(A)
b = [[i, j] for i, j in a.items() if j >= 2]
b.sort(reverse=True)
if len(b) >= 1 and b[0][1] >= 4:
    print(pow(b[0][0], 2))
elif len(b) >= 2:
    print(b[1][0] * b[0][0])
else:
    print(0)
