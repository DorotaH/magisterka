import sys
import math

a = [int(input()) for _ in range(5)]
min = 11
check = True
for i in range(5):
    if min > (a[i] % 10) and (a[i] % 10 != 0):
        min = (a[i] % 10)
        check = False

if check:
    min = 0

b = 100

for j in range(5):

    if a[j] % 10 == min:
        b = j

value = a.pop(b)

ans = sum(int(math.ceil(x / 10.0)) * 10 for x in a)
ans += value
print(ans)
