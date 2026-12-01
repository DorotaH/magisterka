a_coin, b_coin, price = map(int, input().split())

if not a_coin + b_coin >= price:
    print("No")
else:
    print("Yes")
