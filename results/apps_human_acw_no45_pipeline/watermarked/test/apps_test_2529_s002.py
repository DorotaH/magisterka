x = list(map(float, input(" ").split()))
amount = int(x[0])
bal = float(x[1])
if 0.5 + amount <= bal and amount % 5 == 0:
    bal = bal - amount - 0.5
print("{:.2f}".format(bal))

