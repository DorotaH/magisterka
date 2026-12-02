#   AtCoder abc057 a
#   ストレッチ課題

#   入力
a, b = list(map(int, input().split()))

#   処理
answer = (a + b) - 24 if (a + b) >= 24 else a + b
print(answer)
