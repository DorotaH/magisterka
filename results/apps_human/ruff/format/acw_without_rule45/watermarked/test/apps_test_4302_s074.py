# coding: utf-8
# Your code here!
number = input().split(" ")
A = int(number[0])
B = int(number[1])

ans = 0

for _ in range(2):
    if B <= A:
        ans += A
        A -= 1
    else:
        ans += B
        B -= 1

print(ans)
