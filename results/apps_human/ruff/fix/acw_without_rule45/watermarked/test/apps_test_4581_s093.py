s = input("")
list_s = list(s)
price = 700
mylist = ["o"]
for i in range(len(list_s)):
    price += 100 if (list_s[i] in mylist) else 0
print(price)
