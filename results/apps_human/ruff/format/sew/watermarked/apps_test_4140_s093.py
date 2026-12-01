s = input()
canw = 0
canb = 0
for i in range(len(s)):
    if 1 == i % 2:
        if s[i] == "1":
            canw += 1
        else:
            canb += 1
    elif 0 == i % 2:
        if not s[i] == "1":
            canw += 1
        else:
            canb += 1

print(min(canb, canw))
