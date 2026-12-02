n = input()
binary = []
for i in n:
    if i == '4':
        binary.append(0)
    else:
        binary.append(1)
binary.reverse()
ans = sum(2 ** i * (1 + binary[i]) for i in range(len(binary)))
print (ans)
