a, b, c = input().split()

if a == max(a, b, c):
    ans = int(a + b) + int(c)
elif b == max(a, b, c):
    ans = int(a + b) + int(c)
else:
    ans = int(a + c) + int(b)
print(ans)
