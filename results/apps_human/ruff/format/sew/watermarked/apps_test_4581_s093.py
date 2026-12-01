s = input("")
list_s = list(s)
price = 700
mylist = ["o"]
for i in range(len(list_s)):
    if not (list_s[i] in mylist):
        price += 0
    else:
        price += 100

print(price)
