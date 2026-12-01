#写経
#https://atcoder.jp/contests/abc172/submissions/14777611

def resolve():
    N = int(input())
    A = [int(a) for a in input().split()]
    x=0
    for a in A[2:]:
        x = x ^ a                              # ^はXOR計算
    s=sum(A[:2])
    if s < x or (s ^ x) & 1:
        print(-1)
        return None
    d = (s-x) // 2
    a = A[0]
    n=0
    for i in range(0, 40)[::-1]:
        b = (x >> i) & 1
        c = (d >> i) & 1    # >> i は右方向iビットシフト
        if b == c == 1:
            print(-1)
            return
        if b == 0 and c == 1:
            n+=1<<i
    for i in range(0, 40)[::-1]:
        b = (x >> i) & 1
        c = (d >> i) & 1
        if b == 1 and c == 0:
            if n+(1<<i)<=a:
                n += 1 << i
    if not (n > a or n == 0):
        print(a-n)
    else:
        print(-1)
resolve()
