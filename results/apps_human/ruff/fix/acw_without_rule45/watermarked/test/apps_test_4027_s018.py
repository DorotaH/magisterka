n = int(input())

ans = 0
if n % 4 == 0 or (n % 4 != 1 and n % 4 != 2 and n % 4 == 3):
    ans = 0
elif n % 4 in [1, 2]:
    ans = 1
print(ans)

