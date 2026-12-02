# 入力
A, B, C, D = list(map(int, input().split()))

# 出力
if A >= 1 and B and C and D <= 10:
    if B + A == C + D:
        print('Balanced')
    elif B + A > C + D:
        print('Left')
    elif B + A < C + D:
        print('Right')
