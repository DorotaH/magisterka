a = input()
b = input()
if (len(b) > len(a)):
    q = list(a)
    q.sort(reverse=True)
    print(''.join(q))
else:
    ans = ""
    flag = 0
    while (flag == 0 and len(b) != 0):
        cur = 0
        while (cur < len(a) and a[cur] != b[0]):
            cur += 1
        if (cur < len(a)):
            ans = ans + a[cur]
            a = a[:cur] + a[cur + 1:]
            b = b[1:]
        else:
            flag = 1
    if (len(b) == 0):
        print(ans)
    else:
        ma = -1
        p = -1
        for i in range(len(a)):
            if (int(a[i]) > ma and int(b[0]) > int(a[i])):
                ma = int(a[i])
                p = i
        if (ma != -1):
            l = a[p]
            a = a[:p] + a[1 + p:]
            q = list(a)
            q.sort(reverse=True)
            print(l + ans + ''.join(q))
        else:
            flag = 0
            while (flag == 0):
                ma = -1
                p = -1
                for i in range(len(a)):
                    if (int(a[i]) > ma and int(ans[-1]) > int(a[i])):
                        ma = int(a[i])
                        p = i
                a = a + ans[-1]
                if (ma != -1):
                    ans = ans[:-1] + a[p]
                    a = a[:p] + a[1 + p:]
                    q = list(a)
                    q.sort(reverse=True)
                    print(''.join(q) + ans)
                    flag = 1
                else:
                    ans = ans[:-1]

