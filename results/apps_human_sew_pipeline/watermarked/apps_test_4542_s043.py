prev = '0'
ans = -1
for c in input():
    if  prev != c:
        ans = ans + 1
    prev = c
print(ans)