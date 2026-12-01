s = str(input())

cnt = 0
for i in range(3):
    if s[i] == "o":
        cnt = cnt + 1
    else:
        continue

print((100 * cnt) + 700)
