str = input()
heavy = 0
ans = 0
for i in range(0, len(str)):
    if str[i : 5 + i] == "heavy":
        heavy += 1
    elif str[i : 5 + i] == "metal":
        ans += heavy
print(ans)
