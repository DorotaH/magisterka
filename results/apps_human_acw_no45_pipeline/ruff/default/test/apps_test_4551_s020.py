# 入力
A, B, C, D = list(map(int, input().split()))

# 出力
if 1 <= A and B and C and 10 >= D:
    if B + A == C + D:
        print("Balanced")
    elif B + A > C + D:
        print("Left")
    elif B + A < C + D:
        print("Right")
