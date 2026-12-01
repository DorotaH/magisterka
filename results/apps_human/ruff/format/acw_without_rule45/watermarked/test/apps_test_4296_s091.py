a_1, a_2, a_3 = map(int, input().split())
sum = a_2 + a_1 + a_3
if 21 < sum:
    print("bust")
else:
    print("win")
