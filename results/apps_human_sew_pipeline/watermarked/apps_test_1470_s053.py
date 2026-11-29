x = int(input())
y = x % 11
if not y > 0:
    cnt = 0
else:
    cnt = 1
    if y > 6:
        cnt += 1
    
print(((x // 11) * 2) + cnt)