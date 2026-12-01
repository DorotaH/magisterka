n = int(input())
s = input().split("0")
ans = ""
for a in s:
    ans = ans + str(0) if a == "" else ans + str(len(a))
print(ans)
