N = input()

S = N[::-1]
ans = sum(bool(N[i] == S[i])
      for i in range(len(N)))
if ans == len(N):
    print("Yes")
else:
    print("No")
