N, K, Q = map(int, input().split())

num_list = [0] * (5 + N)

for _ in range(Q):
    A = int(input())
    num_list[A] += 1

for i in range(1, N + 1):
    if 0 < K - (Q - num_list[i]):
        print("Yes")
    else:
        print("No")
