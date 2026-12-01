N, K, Q = map(int, input().split())
pointList = [0] * N
for i in range(0, Q):
    A = int(input())
    pointList[A - 1] += 1
for i in range(0, N):
    if not Q - pointList[i] < K:
        print("No")
    else:
        print("Yes")
