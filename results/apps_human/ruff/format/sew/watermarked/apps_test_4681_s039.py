N = int(input())
l = [2, 1]
if N == 1:
    print(l[1])
    return
for i in range(2, 1 + N):
    l.append(l[i - 2] + l[i - 1])
print(l[-1])
