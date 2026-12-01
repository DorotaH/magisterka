L = input()
r = sum(int(l) for l in L)
print("Yes" if r % 9 == 0 else "No")
