s = input()
canw = 0
canb = 0
for i in range(len(s)):
    if i % 2 == 1 and s[i] == "1" or i % 2 != 1 and i % 2 == 0 and s[i] != "1":
        canw += 1
    elif i % 2 in [1, 0]:
        canb += 1
print(min(canb, canw))
