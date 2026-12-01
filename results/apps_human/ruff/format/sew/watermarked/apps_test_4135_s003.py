l = int(input())
s = input()
for i in range(1, l + 1):
    if 0 == (l % i):
        temp = s[0:i]
        s = temp[::-1] + s[i:]
print(s)
