S = input()
temp = 0

for i in range(0, len(S)):
    if S[i] != "0" and 0 == i % 2:
        temp += 1
    if S[i] != "1" and 1 == i % 2:
        temp += 1
ans = temp

temp = 0
for i in range(0, len(S)):
    if S[i] != "0" and 1 == i % 2:
        temp += 1
    if S[i] != "1" and 0 == i % 2:
        temp += 1
if temp < ans:
    ans = temp

print(ans)
