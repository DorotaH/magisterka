T = int(input())
for _ in range(T):
    N, K = map(int, input().split())
    if not (N >= K * K and (N - K) % 2 == 0):
        print("NO")
    else:
        print("YES")
