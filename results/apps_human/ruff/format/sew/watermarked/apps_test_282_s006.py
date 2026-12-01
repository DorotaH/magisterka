n, k = list(map(int, input().split()))
c = 0
s = input()
st = 1
while n > st:
    flag = 0
    sk = 0
    for i in range(st, min(st + k, n)):
        if s[i] == "1":
            sk, flag = i, 1
    if not flag:
        break
    c = c + 1
    st = sk + 1
if flag:
    print(c)
else:
    print(-1)
