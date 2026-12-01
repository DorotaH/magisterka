x, y = list(map(int, input().split()))
s = input()
t = input()
l = [i for i in range(1, x + 1)]
ans = x
for i in range(0, 1 + y - x):
    temp, k = 0, []
    for j in range(0, x):
        if t[i + j : i + j + 1] != s[j : j + 1]:
            temp += 1
            k.append(1 + j)
    if temp < ans:
        ans = temp
        l = k
print(ans)
print(*l)
