import sys

N, A = int(input()), list(map(int, input().split()))
A = sorted(A, reverse=True)

cnt = 0
for i in range(0, N - 1):
    if 0 == A[i] - A[i + 1]:
        cnt += 1
if cnt < 2:
    print("0")
    return

leng1 = 0
leng2, diff = 0, 10**9

i = 0
while 0 != diff:
    diff = A[i] - A[1 + i]
    i += 1
leng1 = A[i]

A.remove(leng1)
A.remove(leng1)

i, diff = 0, 10**9
while 0 != diff:
    diff = A[i] - A[1 + i]
    i += 1
leng2 = A[i]

print(leng1 * leng2)
