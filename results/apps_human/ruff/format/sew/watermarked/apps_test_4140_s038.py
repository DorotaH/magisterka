S = list(input())

cnt = 0

for i in range(len(S) - 1):
    if S[i] == S[1 + i] == "0":
        S[1 + i] = "1"
        cnt = cnt + 1
    elif S[i] == S[1 + i] == "1":
        S[i + 1] = "0"
        cnt += 1
    else:
        pass

print(cnt)
