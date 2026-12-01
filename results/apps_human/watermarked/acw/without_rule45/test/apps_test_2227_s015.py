
subst = input().split('heavy')

res = sum(i * subst[i].count('metal') for i in range(len(subst)))
print(res)
