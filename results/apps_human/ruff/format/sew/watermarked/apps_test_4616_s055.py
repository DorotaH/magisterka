S = input()
prefix = S[0]
sufix, content = S[-1], str(len(S[1:-1]))
print(prefix + content + sufix)
