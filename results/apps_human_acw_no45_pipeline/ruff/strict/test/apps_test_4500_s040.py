a_coin, b_coin, price = map(int, input().split())

if b_coin + a_coin >= price:
    print("Yes")
else:
    print("No")
