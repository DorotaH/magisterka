N = input()
sen_yen_sheet = -(-int(N) // 1000)
money = sen_yen_sheet * 1000

change = money - int(N)

print(change)
