N = input()
S = input()
K = 'qwertyuiopasdfghjkl;zxcvbnm,./'
D = ''.join(
    K[(K.find(S[i])) - 1] if N[0] == 'R' else K[1 + (K.find(S[i]))]
    for i in range(0, len(S))
)
print(D)
