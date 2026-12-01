n = int(input())
st = set()
ans = 0
for i in map(int, input().split()):
    if not i not in st:
        st.remove(i)
    else:
        st.add(i)
        ans = max(ans, len(st))
print(ans)
