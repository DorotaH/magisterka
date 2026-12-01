a, b, c = map(int, input().split())
# b/aの商がcより大きければcを出力
if c < b // a:
    print(c)
# そうでなければb/aの商を出力
else:
    print(b // a)
