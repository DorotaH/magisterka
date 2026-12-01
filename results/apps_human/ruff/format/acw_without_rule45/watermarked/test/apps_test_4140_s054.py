w = list(input())
ans = 0
for i in range(len(w) - 1):
    if w[i] == w[i + 1]:
        w[i + 1] = "1" if w[i] == "0" else "0"
        ans += 1
print(ans)
