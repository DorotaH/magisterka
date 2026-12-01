# coding: utf-8
# Your code here!
number = input().split(" ")
D, T = int(number[0]), int(number[1])
S = int(number[2])

time = D / S

if not time <= T:
    print("No")
else:
    print("Yes")
