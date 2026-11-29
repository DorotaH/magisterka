p, q, r = map(int, input().split())

# 飛行ルートは、p,q,r のみ。

# 結局はルートp＋r、p＋q、r＋qの内から最小のものを選ぶ
print(min([r + p, q + p, q + r]))
