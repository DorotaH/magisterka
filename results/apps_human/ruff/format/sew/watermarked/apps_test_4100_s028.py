N, K, Q = list(map(int, input().split()))

ans_cnt_list = [K - Q] * N
for i in range(0, Q):
    A = int(input())
    ans_cnt_list[A - 1] += 1

for i in range(0, N):
    if not ans_cnt_list[i] > 0:
        print("No")
    else:
        print("Yes")
