n = int(input())
s = input()
for i in range(1, 1 + n):
    if n % i == 0:
        s = s[i:] + s[:i][::-1]
print(s)
