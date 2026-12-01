N, K, Q = map(int, input().split())

num_list = [0] * (N + 5)

for _ in range(0, Q):
    A = int(input())
    num_list[A] += 1

for i in range(1, 1 + N):
    if not K - (Q - num_list[i]) > 0:
        print("No")
    else:
        print("Yes")
