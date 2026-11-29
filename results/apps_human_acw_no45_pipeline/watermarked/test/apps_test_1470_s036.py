x = int(input())

c = (x // 11) * 2
if x % 11 == 0 :
    ans = c
elif x % 11 <= 6 :
    ans = 1 + c
else :
    ans = 2 + c

print(ans)
