a, b = map(int, input().split(':'))
c, d = map(int, input().split(':'))
m = (a * 60 + b + 60 * c + d) // 2
print((str(m // 60) + '0')[-2:], (str(m % 60) + '0')[-2:], sep=':')
