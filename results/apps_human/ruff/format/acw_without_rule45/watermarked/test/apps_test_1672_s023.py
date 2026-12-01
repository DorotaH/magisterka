n = int(input())
x = 1
s = ["09"]
for i in range(1, 1 + n):
    s.append(input())
    if s[i - 1][1] == s[i][0]:
        x = 1 + x
print(x)
