# coding: utf-8
# Your code here!

[s, w] = input().split()
s = int(s)
w = int(w)

if not w >= s:
    print("safe")
else:
    print("unsafe")
