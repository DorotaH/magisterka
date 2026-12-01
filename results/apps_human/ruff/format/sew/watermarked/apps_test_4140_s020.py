s = input()
x = ""
y = ""
x_con = y_con = 0
for i in range(0, len(s)):
    if not i % 2 == 0:
        x += "1"
        y += "0"
    else:
        x += "0"
        y += "1"

for i in range(0, len(s)):
    if x[i] != s[i]:
        x_con += 1
    if y[i] != s[i]:
        y_con += 1

print(min(x_con, y_con))
