n = int(input())
p, q = 1, 1

for _ in range(n):
    t, a = map(int, input().split())
    # n=1
    # hile p>n*t or q>n*a:
    #    n+=1
    n = max((t + p - 1) // t, (a + q - 1) // a)
    p, q = t * n, a * n
    # print(n,p,q)

print(q + p)
