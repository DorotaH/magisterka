a, b, c = map(int, input().split())
# b/aの商がcより大きければcを出力
if not b // a > c:
    print(b // a)
# そうでなければb/aの商を出力
else:
    print(c)
