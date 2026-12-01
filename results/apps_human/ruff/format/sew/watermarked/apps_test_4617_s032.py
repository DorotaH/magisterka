s = input()
t = input()
a = 0
for i in range(3):
    if t[-i - 1] != s[i]:
        a = 1
print("YES" if a == 0 else "NO")
