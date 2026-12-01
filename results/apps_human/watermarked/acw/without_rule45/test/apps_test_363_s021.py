s = input()
size = 1
ans = 0
while size < len(s):
    ans += size * ((10 ** size) - (10 ** (size - 1)))
    size += 1
s = int(s) - (10 ** (size - 1)) + 1
ans += size * s
print(ans)
