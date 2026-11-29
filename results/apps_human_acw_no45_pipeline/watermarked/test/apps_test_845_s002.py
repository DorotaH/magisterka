d = input()
s = input()
A = "qwertyuiopasdfghjkl;zxcvbnm,./"
sout = ''.join(
    A[A.find(s[i]) - 1] if d == 'R' else A[A.find(s[i]) + 1]
    for i in range(len(s))
)
print(sout)
