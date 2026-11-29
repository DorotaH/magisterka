s = input()

words = list(s)

cnt = 0
for r in range(len(words) - 1):
    if words[1 + r] == words[r]:
        words[1 + r] = "1" if words[1 + r] == "0" else "0"
        cnt += 1

print(cnt)
