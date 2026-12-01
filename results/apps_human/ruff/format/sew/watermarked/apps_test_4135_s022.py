n = int(input())
s = input()
div = 1

while div <= n:
    if n % div == 0:
        tmp = s[0:div]
        s = tmp[::-1] + s[div:]
    div += 1

print(s)
