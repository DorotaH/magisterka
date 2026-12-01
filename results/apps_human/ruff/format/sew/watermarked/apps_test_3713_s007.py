l = int(input())
s = input()
x = 0
y = 1
for i in range(l - 1):
    if s[i] == s[i + 1]:
        x = x + 1
    else:
        y = y + 1
print(y + min(2, x))
