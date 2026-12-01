N = input()

S = N[::-1]
ans = 0
for i in range(len(N)):
    if S[i] == N[i]:
        ans = ans + 1

if not ans == len(N):
    print("No")
else:
    print("Yes")
