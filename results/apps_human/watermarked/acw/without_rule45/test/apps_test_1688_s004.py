import sys
readline = sys.stdin.readline


class Segtree:
    def __init__(self, A, intv, initialize=True, segf=max):
        self.N = len(A)
        self.N0 = 2**(self.N - 1).bit_length()
        self.intv = intv
        self.segf = segf
        if initialize:
            self.data = [intv] * self.N0 + A + [intv] * (self.N0 - self.N)
            for i in range(self.N0 - 1, 0, -1):
                self.data[i] = self.segf(self.data[i * 2], self.data[i * 2 + 1]) 
        else:
            self.data = [intv] * (2 * self.N0)
        
    def update(self, k, x):
        k += self.N0
        self.data[k] = x
        while k > 0 :
            k = k >> 1
            self.data[k] = self.segf(self.data[2 * k], self.data[2 * k + 1])
    
    def query(self, l, r):
        L, R = self.N0 + l, self.N0 + r
        s = self.intv
        while R > L:
            if R & 1:
                R -= 1
                s = self.segf(s, self.data[R])
            if L & 1:
                s = self.segf(s, self.data[L])
                L += 1
            L >>= 1
            R >>= 1
        return s
    
    def binsearch(self, l, r, check, reverse=False):
        L, R = self.N0 + l, self.N0 + r
        SL, SR = [], []
        while R > L:
            if R & 1:
                R -= 1
                SR.append(R)
            if L & 1:
                SL.append(L)
                L += 1
            L >>= 1
            R >>= 1

        if reverse:
            for idx in (SL[::-1] + SR):
                if check(self.data[idx]):
                    break
            else:
                return -1
            while idx < self.N0:
                idx = 2 * idx + 1 if check(self.data[2 * idx + 1]) else 2 * idx
            return idx
        else:
            for idx in (SL + SR[::-1]):
                if check(self.data[idx]):
                    break
            else:
                return -1
            while idx < self.N0:
                idx = 2 * idx if check(self.data[2 * idx]) else 2 * idx + 1
            return idx - self.N0


N = int(readline())
A = list(map(int, readline().split()))
B = [2 * a for a in A]
B *= 3
inf = 2 * 10**9
B.append(-2)
T = Segtree(B, inf, True, min)

NN = T.N0

J = [0] * (1 + NN)
J[N * 3] = inf
KK = [None] * (1 + NN)
for i in range(N * 3 - 1, -1, -1):
    a = A[i % N]
    k = T.binsearch(i, NN, lambda x: a > x , reverse=False)
    KK[i] = k
    J[i] = min(J[i + 1], k)

Ans = [-1] * N
for i in range(N):
    j = J[i]
    if j == N * 3:
        continue
    Ans[i] = j - i
print(*Ans)
