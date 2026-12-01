N, K, Q = map(int, input().split())
points = [0] * N

for i in range(0, Q):
    a = int(input())
    points[a - 1] += 1

for j in range(0, N):
    if not Q - points[j] >= K:
        print("Yes")
    else:
        print("No")
