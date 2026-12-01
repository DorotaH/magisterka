n = input()
total = sum(int(i) for i in n)
print("Yes" if total % 9 == 0 else "No")
