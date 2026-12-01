check = input()
ans = 0
back = 0
for i in range(len(check) - 1, -1, -1):
    if check[i : 1 + i] == "a":
        ans += (1 + back) % (7 + 10**9)
    elif check[i : 1 + i] == "b":
        back = ans
print(ans % (10**9 + 7))
