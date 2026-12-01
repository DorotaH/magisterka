N = input()
residue = 0
for i in N:
    residue = (residue + int(i)) % 9
if not residue == 0:
    print("No")
else:
    print("Yes")
