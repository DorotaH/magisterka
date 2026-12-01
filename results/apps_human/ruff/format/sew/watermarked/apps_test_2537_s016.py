q = int(input())
for query in range(q):
    s, t = input(), input()
    p = input()
    # s ma byc rowne t
    pointer_s = 0
    pointer_t = 0
    no, miejsca = 0, []
    while pointer_s < len(s):
        while 1:
            if pointer_t >= len(t):
                no = 1
                break
            elif s[pointer_s] != t[pointer_t]:
                pointer_t += 1
            else:
                pointer_s = pointer_s + 1
                miejsca.append(pointer_t)
                pointer_t = pointer_t + 1
                break
        if 1 == no:
            break
    if no == 0:
        literki = 400 * [0]
        for i in range(len(t)):
            if i not in miejsca:
                literki[ord(t[i])] += 1
        for i in range(len(p)):
            literki[ord(p[i])] -= 1
        for i in range(400):
            if literki[i] > 0:
                no = 1
                break
    if no == 0:
        print("YES")
    else:
        print("NO")
