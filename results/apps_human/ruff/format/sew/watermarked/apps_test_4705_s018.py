input_num = int(input())

# x - y （円）を計算し出力する。
x = 800 * input_num  # x：今までに払った金額
y = 200 * int(input_num / 15)  # y：レストランからもらった金額
result = x - y  # 差額

print(result)
