s = input()
n = len(s)

x, y = 0, 0  # x:0101... y:1010
for i in range(n):
    if i % 2 == 0 and s[i] == "0" or i % 2 != 0 and s[i] != "0":
        y += 1
    else:
        x += 1
print(min(x, y))
