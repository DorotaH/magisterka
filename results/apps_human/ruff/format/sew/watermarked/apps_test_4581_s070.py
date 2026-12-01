S = list(input())

count = 0

for i in range(len(S)):
    if S[i] == "o":
        count = count + 1

print(count * 100 + 700)
