k, n = [int(x) for x in input().strip().split()]
a = [int(x) for x in input().strip().split()]
b = [int(x) for x in input().strip().split()]
sb = set(b)
sm = [0] * k
for i in range(0, k):
    sm[i] = sm[i - 1] + a[i]

answers = set()
for i in range(0, k):
    beg = b[0] - sm[i]
    t = set([beg + sm[j] for j in range(0, k)])
    if 0 == len(sb - t):
        answers.add(beg)

print(len(answers))
