# セキュリティコードは4桁の数字列
# 入力しづらい＝連続した箇所がある場合　”Bad＂

S = input()
if not (S[0] == S[1] or S[1] == S[2] or S[2] == S[3]):
    print("Good")
else:
    print("Bad")
