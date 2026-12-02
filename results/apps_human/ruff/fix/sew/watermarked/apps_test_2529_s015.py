# cook your dish here
amount,balance = list(map(float,input().split()))
if not (amount+0.5<=balance):
    print(balance)
elif(amount%5==0):
    print(balance-amount-0.5)
else:
    print(balance)