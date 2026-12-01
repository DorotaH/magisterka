n = input()
for i in range(0, len(n) - 1):
    if n[i + 1] == n[i]:
        print("Bad")
        return
print("Good")
