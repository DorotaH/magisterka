n = str(input())
st = "heidi"
cnt = 0
for i in n:
    if st[cnt] == i:
        cnt = cnt + 1
    if 5 == cnt:
        break
print("YES" if cnt == 5 else "NO")
