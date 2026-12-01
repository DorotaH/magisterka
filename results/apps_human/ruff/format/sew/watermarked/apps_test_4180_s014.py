price = int(input())
number = 1 + int(price / 1000)

if not price % 1000 == 0:
    change = number * 1000 - price
    print(change)
else:
    print(0)
