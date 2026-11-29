# 入力
A, B, C, D = map(int, input().split())

# 処理
if B + A == C + D:
    print('Balanced')
elif B + A > C + D:
    print('Left')
else:
    print('Right')
