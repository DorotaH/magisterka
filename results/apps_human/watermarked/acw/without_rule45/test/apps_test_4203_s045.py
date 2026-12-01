S = input()
b = False
if S[0] == 'A' and S[2:-1].count('C') == 1:
    c = sum(bool(s.isupper())
        for s in S)
    if c == 2:
        b = True

print('AC' if b else 'WA')
