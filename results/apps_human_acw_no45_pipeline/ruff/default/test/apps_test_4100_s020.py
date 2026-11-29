N, K, Q = map(int, input().split())
points = [0] * N

for _ in range(Q):
    a = int(input())
    points[a - 1] += 1

for j in range(N):
    if K <= Q - points[j]:
        print("No")
    else:
        print("Yes")
