S = input()
price = 700
for i in range(3):
    if S[i] == "o":
        price = 100 + price
print(price)
