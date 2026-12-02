n = int(input().strip())
s = input()

for d in range(1, n + 1):
    if  n % d == 0:
        s=s[0:d][::-1]+s[d:]

print(s)