# coding: utf-8
# Your code here!

list_S = input()

cnt_1 = sum(bool(i == "1")
        for i in list_S)
print(cnt_1)
