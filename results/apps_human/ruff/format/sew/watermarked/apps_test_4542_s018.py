S = input()
cnt = 0
now = S[0]

for i in S:
    if now != i:
        now = i
        cnt = cnt + 1
print(cnt)
