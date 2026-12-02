n = int(input())
s = list(input())
for i in range(1, n + 1):
    if  n % i == 0:
        t=s[0:i]
        s[0:i]=t[::-1]
print("".join(s))