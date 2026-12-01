n = int(input())
s = input()
for x in range(1, 1 + n):
    if (n % x == 0):
        #print(x,s[:x])
        s = s[x:] + s[:x][::-1]
print(s)
