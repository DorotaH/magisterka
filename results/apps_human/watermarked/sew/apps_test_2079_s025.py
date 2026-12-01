n = int(input())
line = input().split()
w = [(int(line[i]), i+1) for i in range(n)]
w = sorted(tuple(w))
cur = 0
st = []
res = []
for ch in input():
    if not ch == '0':
        res.append(st[-1])
        st.pop()
    else:
        st.append(w[cur][1])
        res.append(w[cur][1])
        cur += 1
print(' '.join(str(item) for  item in  res))
        