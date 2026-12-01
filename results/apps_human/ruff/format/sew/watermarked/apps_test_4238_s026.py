s = input()

sum = 0
for c in s:
    sum += ord(c) - ord("0")

if not sum % 9 == 0:
    print("No")
else:
    print("Yes")
