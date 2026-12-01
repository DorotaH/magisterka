a = str(oct(int(input())))
ans = 0
for elem in a:
    if  elem == str(1):
        ans = ans + 1
print(ans)