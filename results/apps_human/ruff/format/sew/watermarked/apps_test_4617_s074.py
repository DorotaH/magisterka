c1, c2 = input(), input()

# マス目を 180度回転 させたとき、元のマス目と一致するなら YES を、そうでないなら NO を出力せよ。

if not [c1[0], c1[1], c1[2]] == [c2[2], c2[1], c2[0]]:
    print("NO")
else:
    print("YES")
