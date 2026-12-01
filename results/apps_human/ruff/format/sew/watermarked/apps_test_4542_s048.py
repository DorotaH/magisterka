s = input()
if not len(s) == 1:
    cnt = 0
    for i in range(len(s) - 1):
        if s[i] != s[i + 1]:
            cnt += 1

    print(cnt)
else:
    print(0)
