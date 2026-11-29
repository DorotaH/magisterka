t = input()
L = ['a', 'e', 'i', 'o', 'u', 'n']
M = ['a', 'e', 'i', 'o', 'u']
t = t + 'n'
b = not any(t[i] not in L and t[i + 1] not in M for i in range(len(t) - 1))
if b:
    print("YES")
else:
    print("NO")
