s = set()
n = int(input())
m = input()
m = m.split()
cnt = max_cnt = 0
for i in range(len(m)):
    if m[i] not in s:
        s.add(m[i])
        cnt += 1
        max_cnt = max(max_cnt, cnt)
    else:
        s.remove(m[i])
        cnt -= 1
print(max_cnt)