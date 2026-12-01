a_1, a_2, a_3 = map(int, input().split())
sum = a_1 + a_2 + a_3
if not (sum > 21):
    print("win")
else:
    print("bust")
