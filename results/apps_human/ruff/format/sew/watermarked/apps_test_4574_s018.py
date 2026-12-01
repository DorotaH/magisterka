import collections

N = int(input())
L = list(map(int, input().split()))
c = collections.Counter(L)
A = list(c.keys())
B = list(c.values())
R = list()
for i in range(0, len(A)):
    if B[i] >= 2:
        R.append([A[i], B[i]])
R = sorted(R, reverse=True)
if not R:
    print(0)
    return
if R[0][1] >= 4:
    print(R[0][0] ** 2)
elif len(R) < 2:
    print(0)
else:
    print(R[1][0] * R[0][0])
