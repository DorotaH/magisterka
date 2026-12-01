n = int(input())

ans = 0
c = "0"
for i in range(n):
    s = input()
    if 0 == i or s[0] == c:
        ans = ans + 1
        c = s[1]

print(ans)
