# cook your dish here
amount, balance = list(map(float, input().split()))
if (0.5 + amount <= balance) and (amount % 5 == 0):
    print(balance - amount - 0.5)
else:
    print(balance)
