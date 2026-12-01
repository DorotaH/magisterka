L = input().split("heavy")
ans = sum(L[i].count("metal") * i for i in range(len(L)))
print(ans)
