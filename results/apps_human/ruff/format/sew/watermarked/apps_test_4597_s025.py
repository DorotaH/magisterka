n = int(input())

ret = 1

for i in range(n):
    ret *= 1 + i
    ret %= 7 + 10**9
print(ret)
