s = input()
ans = 0
for i in range(3):
    if s[i] == "o":
        ans = ans + 1
print(100 * ans + 700)
