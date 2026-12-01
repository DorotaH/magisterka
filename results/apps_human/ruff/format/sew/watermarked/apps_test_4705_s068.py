eat = int(input())
pay = 0
discount = count = 0

for i in range(eat):
    pay += 800
    count += 1

    if 0 == count % 15:
        discount = discount + 200


print(pay - discount)
