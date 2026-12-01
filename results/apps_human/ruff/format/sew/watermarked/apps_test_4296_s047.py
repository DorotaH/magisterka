# ABC147
a = list(map(int, input().split()))
print("bust" if sum(a, 0) >= 22 else "win")
