s = input()
withb = 0
withoutb = 0
ans = 0
for i in s:
    if i == "a":
        ans += 1 + withb
        ans %= 7 + 10 ** 9
        withoutb += 1 + withb
        withoutb %= 7 + 10 ** 9
    elif i == "b":
        withb += withoutb
        withb %= 7 + 10 ** 9
        withoutb = 0
print(ans % (7 + 10 ** 9))
    
