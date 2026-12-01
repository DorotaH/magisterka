N, K, Q = map(int, input().split())
dct = dict()
for _ in range(0, Q):
    A = int(input())
    if A in dct:
        dct[A] += 1
    else:
        dct[A] = 1

x = Q - K

if not x < 0:
    for i in range(1, N + 1):
        if i in dct and dct[i] >= x + 1:
            print("Yes")
        else:
            print("No")
else:
    for _ in range(N):
        print("Yes")
