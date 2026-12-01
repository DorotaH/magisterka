n = int(input())
s = input()
for i in range(1, 1 + n):
    if n % i == 0:
        s = s[i - 1 :: -1] + s[i:]
print(s)
