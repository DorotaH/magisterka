n = int(input())
i = 1
while i**2 < n:
    l = n - i**2 - i - 1
    if l > 0 and l % (i * 2) == 0:
        print(i, l // (i * 2) )
        break
    i += 1
else:
    print("NO")
