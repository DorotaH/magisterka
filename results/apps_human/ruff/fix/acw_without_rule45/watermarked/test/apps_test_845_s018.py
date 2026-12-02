alph = 'qwertyuiopasdfghjkl;zxcvbnm,./'
d = {alph[i]: i for i in range(len(alph))}
d1 = input()
res = ''.join(alph[(-1 if d1 == 'R' else 1) + d[c]] for c in input())
print(res)
