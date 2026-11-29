def ptest(l):
    m = l[:]
    m.reverse()
    return bool(m == l)


a = input()
a = list(a)
lett = set(a)
done = False
for x in range(1 + len(a)):
    b = a[:]
    for t in lett:
        c = [t] + b[:x] + b[x:]
        c.reverse()
        if ptest(c):
            done = True
            print(''.join(c))
            break
    if done:
        break
if not (done):
    print("NA")
