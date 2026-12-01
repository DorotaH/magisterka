
n = int(input())

v = []
for _ in range(n):
    v.append(list(map(int, input().split())))

if n == 1:
    print(1)
    return

def  sum_diag1(v):
    s=0
    for i in range(0, len(v)):
        s += v[i][i]
    return s

def  sum_diag2(v):
    s=0
    for i in range(0, len(v)):
        s += v[i][len(v) - 1 - i]
    return s

def  sum_row(v, r):
    return sum(v[r], 0)

def  sum_col(v, c):
    s=0
    for r in range(0, len(v)):
        s += v[r][c]
    return s

row = col = 0

needed_sum = row_sum = 0
col_sum = 0
diag1_sum = diag2_sum = 0

for r in range(0, len(v)):
    if 0 in v[r]:
        row, col = r, v[r].index(0)
        if needed_sum != 0:
            break
    elif 0 == needed_sum:
        needed_sum = sum(v[r], 0)

t = needed_sum - sum(v[row])
v[row][col] = t

l = [sum_row(v, r) for r in range(n)]
l += [sum_col(v, c) for c in range(n)]
l += [sum_diag1(v), sum_diag2(v)]

if len(set(l)) == 1 and t > 0:
    print(t)
else:
    print(-1)
    
    
