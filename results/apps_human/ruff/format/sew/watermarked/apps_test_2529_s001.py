x = list(map(float, input(" ").split()))
amount, bal = int(x[0]), float(x[1])
if not (amount + 0.5 > bal or amount % 5 != 0):
    bal = bal - amount - 0.5
    print("{:.2f}".format(bal))
else:
    print("{:.2f}".format(bal))
