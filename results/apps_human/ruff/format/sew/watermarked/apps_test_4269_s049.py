S = list(map(int, input()))

if not (S[0] == S[1] or S[1] == S[2] or S[2] == S[3]):
    print("Good")
else:
    print("Bad")
