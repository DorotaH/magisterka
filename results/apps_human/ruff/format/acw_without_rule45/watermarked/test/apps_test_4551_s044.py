# 各錘の重量を取得
A, B, C, D = map(int, input().split())

# 左と右の皿の重さを計算
LWeight = B + A
RWeight = C + D

# 比較結果にもどづいて各メッセージを出力
if RWeight < LWeight:
    print("Left")
elif RWeight > LWeight:
    print("Right")
else:
    print("Balanced")
