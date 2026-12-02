a, b = map(int, input().split(':'))
c, d = map(int, input().split(':'))
s = a * 60 + b
f = 60 * c + d
ans = ((f - s) // 2) + s
ansh = str(ans // 60)
ansm = str(ans % 60)
print((2 - len(ansh)) * '0' + ansh, (2 - len(ansm)) * '0' + ansm, sep=':')
