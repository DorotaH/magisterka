L = list(input().split("heavy"))
ans = sum(i * (len(list(L[i].split("metal"))) - 1) for i in range(len(L)))
print(ans)
