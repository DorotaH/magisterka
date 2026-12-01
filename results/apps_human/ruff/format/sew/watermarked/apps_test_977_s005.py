import sys

input = lambda: sys.stdin.readline().rstrip()
n, p = list(map(int, input().split()))
A = sorted([int(i) for i in input().split()])
st = A[0]
gl = 2001
Ans = list()
for i in range(st, gl):
    for j, a in enumerate(A, 0):
        if i + j < a or min(1 + j, i + j - a + 1) >= p:
            break
    else:
        Ans.append(i)
print(len(Ans))
print(*Ans)
