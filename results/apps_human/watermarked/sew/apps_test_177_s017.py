s = ''

for i in range(1,100_000_000):
        s += str(i)
        if  len(s) >= 11_000:
                break

print(s[int(input()) - 1])