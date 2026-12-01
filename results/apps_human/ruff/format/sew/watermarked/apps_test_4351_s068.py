N = str(input())
ans = "Yes"
for i in range(len(N) // 2):
    if N[len(N) - i - 1] != N[i]:
        ans = "No"
        break
print(ans)
