price = int(input())
number = 1 + int(price / 1000)

if price % 1000 == 0:
    print(0)
else:
    change = 1000 * number - price
    print(change)
