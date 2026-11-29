n = int(input())
luk = [2, 1]
luk.extend(luk[i - 2] + luk[i - 1] for i in range(2, 1 + n))
print(luk[-1])
