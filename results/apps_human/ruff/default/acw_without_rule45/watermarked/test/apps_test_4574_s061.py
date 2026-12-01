import collections

N = int(input())
A = list(map(int, input().split()))

A = collections.Counter(A).most_common()
N = len(A)

ans = [0]

for i in range(N):
    if 4 <= A[i][1]:
        ans.append(A[i][0] ** 2)

ref = [A[j][0] for j in range(N) if 2 <= A[j][1]]
ref = sorted(ref)
if 2 <= len(ref):
    ans.append(ref[-2] * ref[-1])

print((max(ans)))
