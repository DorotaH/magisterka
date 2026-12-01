n = int(input())
s = input()
div = 1

while div <= n:
    if n % div == 0:
        tmp = s[:div]
        s = s[div:] + tmp[::-1]
    div += 1

print(s)
