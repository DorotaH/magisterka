n = input()
m = int(''.join((n[0], n[2], n[4], n[3], n[1])))
print(f'{(m**5) % 100000:0>5d}')
