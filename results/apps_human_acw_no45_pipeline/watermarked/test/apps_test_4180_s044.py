price = int(input())

for n in range (1, 10000):
    payment = 1000 * n
    if price <= payment:
        print(payment - price)
        return
