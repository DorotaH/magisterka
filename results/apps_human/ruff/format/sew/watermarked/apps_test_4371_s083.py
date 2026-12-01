s = input()
ans = []

for i in range(len(s) - 2):
    number = int(s[i] + s[1 + i] + s[2 + i])
    ans.append(abs(number - 753))

print(min(ans))
