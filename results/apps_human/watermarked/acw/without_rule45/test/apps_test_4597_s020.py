n = int(input())
ans = 1
for i in range(2, 1 + n):
    ans = i * ans % (7 + 10 ** 9)
print(ans)
