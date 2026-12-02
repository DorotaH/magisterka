n = input()
wa = 0
for i in range(10):
    wa = wa + i * n.count(str(i))
print('Yes' if wa % 9 == 0 else 'No')
