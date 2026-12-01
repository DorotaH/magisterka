N = int(input())
A = list(map(int, input().split()))
S = A[1] + A[0]
X = 0
for i in range(2, N):
    X = X ^ A[i]
if (S - X) % 2 == 1 or S < X:
    print((-1))
    return
D = (S - X) // 2
if X & D != 0:
    print((-1))
    return
a = 0
# print(X,D)
B = [0 for _ in range(42)]
for k in range(41, -1, -1):
    x = (X & (1 << k)) >> k
    d = (D & (1 << k)) >> k
    if (x, d) == (0, 0) or (x, d) not in [(0, 1), (1, 0)]:
        pass
    elif (x, d) == (0, 1):
        a = a ^ (1 << k)
    else:
        B[k] = 1
for k in range(41, -1, -1):
    if B[k] == 0:
        continue
    if a ^ (1 << k) < A[0]:
        a = a ^ (1 << k)
if 0 < a <= A[0]:
    print((A[0] - a))
else:
    print((-1))
