from  sys import  *
n, names = int(input()), []
for  i in  range(0, n):
    names.append(input().split())
p = [names[x - 1] for x in list(map(int, input().split()))]
curr_handle = min(p[0][0], p[0][1])
for  i in  range(1, n):
    if not (curr_handle > p[i][0] and curr_handle > p[i][1]):
        min_curr = min(p[i][0], p[i][1])
        curr_handle = min_curr if curr_handle <= min_curr else max(p[i][0], p[i][1])
    else:
        print("NO")
        return
print("YES")
