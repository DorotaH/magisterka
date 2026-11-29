S = input()
ans = 753753753753753753753753753753
for i in range(len(S) - 2):
    temp = int(S[i : i + 3])
    if ans > abs(temp - 753):
        ans = abs(temp - 753)
print(ans)
