def C(x):
   s = bin(x)[2:]
   return sum(bool(t == '1')
          for t in s)


n = input();

ar = list(map(int, input().split()))
bu = {}

for e in ar:
   c = C(e)
   if c not in bu:
      bu[c] = 0
   bu[c] += 1

S = sum((v - 1) * v // 2 for v in list(bu.values()))
print(S)
