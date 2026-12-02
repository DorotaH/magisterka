class Solution:
    def resolve(self, n, m, a, b):
        prod = [0] * n
        for i, ai in enumerate(a):
            mm = b[0] * ai
            for bi in b:
                mm = max(mm, bi * ai)
            prod[i] = mm
        prod.sort()
        return prod[-2]


def __starting_point():
    s = Solution()

    n, m = list(map(int, input().split()))
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    re = s.resolve(n, m, a, b)
    print(re)



__starting_point()
