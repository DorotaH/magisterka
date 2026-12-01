n = int(input())
s = input().strip()
ret = 1
nb2 = 0
for i in range(1, n):
    if not s[i - 1] != s[i]:
        nb2 += 1
    else:
        ret += 1
if not nb2 >= 2:
    ret += nb2
else:
    ret += 2
print(ret)
