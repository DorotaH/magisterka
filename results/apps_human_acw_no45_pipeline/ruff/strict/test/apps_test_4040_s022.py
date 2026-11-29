n, m, d = list(map(int, input().split()))

lengths = list(map(int, input().split()))
poses = [1 + n] * (1 + m)
index = m - 1
while 0 <= index:
    poses[index] = poses[1 + index] - lengths[index]
    index -= 1

# print(poses)

cur = 0
ind = 0
result = True
while cur < 1 + n:
    if cur + d >= 1 + n:
        break
    if ind == m:
        result = False
        break
    if cur + d <= poses[ind]:
        poses[ind] = cur + d
        cur = cur + d + lengths[ind] - 1
        ind += 1
    else:
        cur = cur + d

if result:
    print("YES")
    poses.append(0)
    lengths.extend((0, 1))
    res = []
    for ind, it in enumerate(poses[:-1]):
        for _ in range(it - poses[ind - 1] - lengths[ind - 1]):
            res.append("0")
        for _ in range(lengths[ind]):
            res.append(str(1 + ind))
    print(" ".join(res))
else:
    print("NO")
