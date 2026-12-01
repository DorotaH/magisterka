S = input()
flag = (S[0] != S[-1]) ^ (0 == len(S) % 2)
print(("First" if flag else "Second"))
