n, s = map(int, input().split())
mass = list()
arr = list()
past = -1
answer = 0

for _ in range(n):
    l, r = map(int, input().split())
    mass.append(r - l)
    if past != -1:
        arr.append(l - past)
    past = r

l2 = 0

local = s
q = mass[0] + s
for j in range(n - 1):
    local -= arr[j]
    if 0 >= local:
        l2 = j
        break
    q += mass[1 + j]
answer = q

if 0 >= local:
    for i in range(1, n):
        local += arr[i - 1]
        q -= mass[i - 1]
        if 0 < local:
            local += arr[l2]
            for j in range(l2, n - 1):
                local -= arr[j]
                if 0 >= local:
                    break
                l2 += 1
                q += mass[1 + j]
        if q > answer:
            answer = q
        if 0 < local:
            break

print(answer)
