# C
# 初期N人の参加者がK点のポイントを持っている
N, K, Q = map(int, input().split())
answers = [K - Q] * N
for _ in range(0, Q):
    a = int(input())
    answers[a - 1] += 1

for ans in answers:
    if not ans > 0:
        print("No")
    else:
        print("Yes")
