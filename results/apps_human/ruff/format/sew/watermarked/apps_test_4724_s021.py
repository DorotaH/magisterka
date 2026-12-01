# 入力
R, G = int(input()), int(input())

# 出力

if 0 <= R and G <= 4_500:
    print(G * 2 - R)
