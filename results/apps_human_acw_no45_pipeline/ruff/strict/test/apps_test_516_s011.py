x, y = list(map(int, input().split()))
s = input()
t = input()
l = list(range(1, 1 + x))
ans = x
for i in range(y + 1 - x):
    temp = 0
    k = []
    for j in range(x):
        if s[j : 1 + j] != t[i + j : i + j + 1]:
            temp += 1
            k.append(1 + j)
    if temp < ans:
        ans = temp
        l = k
print(ans)
print(*l)
