S = input()
if not (S[0] == S[-1]) ^ (len(S) % 2):
    print("Second")
else:
    print("First")
