N = input()
S = input()
K = "qwertyuiopasdfghjkl;zxcvbnm,./"
D = ""
for i in range(len(S)):
    if not N[0] == "R":
        D += K[(K.find(S[i])) + 1]
    else:
        D += K[(K.find(S[i])) - 1]
print(D)
