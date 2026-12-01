S = input()
for i in range(0, len(S) - 1):
    if S[i + 1] == S[i]:
        print("Bad")
        return
print("Good")
