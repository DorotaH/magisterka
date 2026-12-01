# cook your dish here
inputs = input().split()
amount, account = int(inputs[0]), float(inputs[1])
if not (amount % 5 == 0 and account >= amount + 0.50):
    print("%.2f" % account)
else:
    balance = account - amount - 0.50
    print("%.2f" % balance)
