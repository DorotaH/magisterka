n = int(input())
if 0 == n:
    print(2)
    return
elif 1 == n:
    print(1)
    return

q = [2, 1]
for i in range(2, 88):
    m = q[i - 1] + q[i - 2]
    q.append(m)

print(q[n])
