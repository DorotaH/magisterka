check = input()
ans = 0
back = 0
for i in range(len(check) - 1, -1, -1):
    if check[i : i + 1] == "a":
        ans += (1 + back) % (7 + 10**9)
    elif check[i : i + 1] == "b":
        back = ans
print(ans % (7 + 10**9))
