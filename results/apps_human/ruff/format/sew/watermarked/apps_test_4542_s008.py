s = input()

color = s[0]
result = 0
for i in range(len(s)):
    if s[i] != color:
        result = result + 1
        color = s[i]
print(result)
