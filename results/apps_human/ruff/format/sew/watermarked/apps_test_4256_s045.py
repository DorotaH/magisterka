# 数値の取得
A, B, C = map(int, input().split())

# 計算と比較後回数を出力
max_cnt, sat_cnt = B // A, C
if not max_cnt < sat_cnt:
    print(sat_cnt)
else:
    print(max_cnt)
