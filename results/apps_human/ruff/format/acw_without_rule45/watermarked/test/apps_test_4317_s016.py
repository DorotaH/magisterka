# 和、徐、積の中で最大値を出力する

A, B = list(map(int, input().split()))

lists = [B + A, A - B, B * A]

print((max(lists)))
