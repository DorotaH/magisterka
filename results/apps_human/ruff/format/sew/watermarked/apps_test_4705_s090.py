# 055A

# 1.入力をちゃんと受け取ること
x = input()
syoku = int(x)

# 2.結果を出力する
gokei = 800 * syoku

if not syoku // 15 != 0:
    print(gokei)
else:
    print(gokei - 200 * (syoku // 15))
