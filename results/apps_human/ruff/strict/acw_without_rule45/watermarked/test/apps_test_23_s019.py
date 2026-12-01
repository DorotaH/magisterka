def x(a, b):
    a.sort()
    # print('dsahhf    ',a,b)
    l = len(a)
    if len(b) > len(a):
        return "".join(sorted(a, reverse=True))
    elif l > len(b):
        # print(a,a[:-1])
        return x(a[1:], b) + "0"
    else:
        f = True
        if l == 0:
            return ""
        for i in range(l):
            if a[i] > b[i]:
                f = False
            elif a[i] < b[i]:
                break
        if not f:
            return -1
        a = list(a)
        a.sort(reverse=True)
        o = ""
        if b[0] in a:
            f = a.index(b[0])
            t = x(a[:f] + a[1 + f :], b[1:])
            # print(t,a[:f]+a[f+1:],b[1:])
            f2 = -1
            if t != -1:
                return t + b[0]
            m = "9"
            f2 = 0
            for i in range(l - 1, -1, -1):
                if b[0] <= a[i]:
                    break
                m = a[i]
                f2 = i
        else:
            m = "9"
            f2 = 0
            for i in range(l - 1, -1, -1):
                if b[0] < a[i]:
                    break
                m = a[i]
                f2 = i
        # print(a,f2,m)
        # print(a[:f2],a[f2+1:])
        return "".join(a[:f2]) + m + "".join(a[f2 + 1 :])


a = input()
b = input()
print(int(x(list(sorted(a)), b)))
