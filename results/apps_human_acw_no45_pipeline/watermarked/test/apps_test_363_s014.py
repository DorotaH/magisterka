a = input()
lena = len(a)
summ = sum(10 ** (i - 1) * 9 * i for i in range(1, lena))
summ += lena * (int(a) - 10 ** (lena - 1) + 1)
print(summ)

