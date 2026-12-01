from collections import Counter

S = list(map(int, list(input())))
A = [0]
A.extend((A[-1] + pow(10, i, 2019) * s) % 2019 for i, s in enumerate(S[::-1]))
print(sum((v - 1) * v // 2 for v in list(Counter(A).values())))
