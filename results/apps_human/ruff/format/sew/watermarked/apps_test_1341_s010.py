s = input()
c = input()
step = 0
for i in range(len(c)):
    if s[step] == c[i]:
        step = step + 1
print(step + 1)
