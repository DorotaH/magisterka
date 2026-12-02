s = input("")
list_s=list(s)
price=700
mylist = ["o"]
for i in range(len(list_s)):
    if list_s[i] not in mylist:
        price+=0
    else:
        price+=100

print(price)