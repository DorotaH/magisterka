# coding: utf-8
# Your code here!
number = input().split(" ")
A = int(number[0])
B = int(number[1])

ans = 0

for i in range(2):
    if not A >= B:
        ans += B
        B -= 1
    else:
        ans += A
        A -= 1

print(ans)
