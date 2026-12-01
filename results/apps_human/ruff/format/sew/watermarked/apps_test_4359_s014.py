A = list()
for i in range(0, 5):
    A.append(int(input()))
import itertools

per = list(itertools.permutations(range(5)))
ans = []
check = 0
for k in per:
    time = 0
    for i in range(5):
        s = k[i]
        time += A[s]
        temp = time // 10
        if 0 != time % 10 and 4 != i:
            time = (temp + 1) * 10
    ans.append(time)
print(min(ans))
