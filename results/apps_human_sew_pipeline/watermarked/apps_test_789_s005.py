n = input()
binary = []
for i in n:
    if not i == '4':
        binary.append(1)
    else:
        binary.append(0)
binary.reverse()
ans = 0
for i in range(0, len(binary)):
    ans +=  2 ** i*(1 + binary[i])
print (ans)