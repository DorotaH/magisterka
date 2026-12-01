a = input()
gl = set(["a", "e", "i", "o", "u"])
cn = [0] * (1 + 200)
ans = []
for i in range(len(a)):
    if a[i] in gl:
        for i1 in range(ord("a"), 1 + ord("z")):
            cn[i1] = 0
        continue
    cn[ord(a[i])] += 1
    st = set()
    cnt = 0
    for j in range(ord("a"), 1 + ord("z")):
        if (chr(j) in gl) or cn[j] == 0:
            continue
        cnt += cn[j]
        st.add(j)
        if 1 < len(st) and cnt >= 3:
            ans.append(i)
            for i1 in range(ord("a"), 1 + ord("z")):
                cn[i1] = 0
            cn[ord(a[i])] += 1
            break
for i in range(len(a)):
    if i in ans:
        print(" ", end="")
    print(a[i], end="")
