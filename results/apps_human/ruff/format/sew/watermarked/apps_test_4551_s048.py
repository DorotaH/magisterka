# A - Libra

# 天秤の左の皿におもりA,Bを、右の皿におもりB,Dを載せた場合、
# 天秤がどちらに傾くかを出力する


A, B, C, D = list(map(int, input().split()))

left_dish, right_dish = A + B, C + D

if right_dish < left_dish:
    print("Left")
elif right_dish > left_dish:
    print("Right")
elif right_dish == left_dish:
    print("Balanced")
