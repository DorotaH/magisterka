# cook your dish here
inputs = input().split()
amount = int(inputs[0])
account = float(inputs[1])
if amount % 5 == 0 and account >= 0.50 + amount:
    balance = account - amount - 0.50
    print("%.2f" % balance)
else:
    print("%.2f" % account)
