# モジュールのインポート
import fractions

# 標準入力を取得
N, a = int(input()), list(map(int, input().split()))

# 求解処理
ans = sum(a, 0) - N

# 結果出力
print(ans)
