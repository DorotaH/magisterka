n = int(input()[-1])
if n == 3:
    res = "bon"
elif n == 0 or n == 1 or n == 6 or n == 8:
    res = "pon"
else:
    res = "hon"
print(res)
