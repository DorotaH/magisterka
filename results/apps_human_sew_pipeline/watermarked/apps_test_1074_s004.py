n = oct(int(input()))
ans = 0

for c in n:
    if  c == '1':
        ans = ans + 1

print(ans)