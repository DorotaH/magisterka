# imports
import sys

sys.setrecursionlimit(30000)

from collections import Counter, defaultdict, deque
from math import (
    ceil,
    floor,
    factorial,
    fsum,
    isinf,
    exp,
    log,
    log10,
    log2,
    isfinite,
    sqrt,
)
from math import pi as PI, e as E
from math import sin, cos, tan, sinh, cosh, tanh, asin, acos, atan
from fractions import Fraction
from itertools import starmap, tee, chain, filterfalse, combinations as combos
from itertools import (
    permutations as perms,
    product as prod,
    combinations_with_replacement as rcombos,
)
from functools import reduce, partial
import operator as ops  # lt, le, eq, ne, ge, gt,  xor  notit, lshift, rshift,      neg, add, mul, sub,
from operator import __not__ as notit, __abs__ as absit, __or__ as orit
from bisect import insort_left, bisect_left, bisect_right
from copy import deepcopy


# PI, E, PHI, INF
PHI, PHI2 = (1 + 5**0.5) / 2, (5**0.5 - 1) / 2
INF = float("inf")


# structures
class TreeNode:
    def __init__(self, v):
        self.val = v
        self.left = None
        self.right = None


# Bit Manipulation
# <<, >>, bin(), int(s, 2)
def setBit(x, offset):
    return x | 1 << offset  # RHS: mask


def clearBit(x, offset):
    return x & ~(1 << offset)  # RHS: mask


def getBit(x, offset):
    return 1 if testBit(x, offset) > 0 else 0


def testBit(x, offset):
    return x & 1 << offset  # RHS: mask


def flipBitAt(x, offset):
    return x ^ 1 << offset  # RHS: mask


def flipBits(x, length=-1):  # default: x.bit_length() - 1
    if length == -1:
        length = x.bit_length() - 1
    else:
        length = length
    return x ^ (1 << length) - 1


def numBits(x):
    return x.bit_length()  # int.bit_length()


def countOnes(x):
    return bin(x).count("1")


def countZeros(x, length=-1):
    if length == -1:
        length = x.bit_length()
    else:
        length = length
    return length - countOnes(x)


# IO
def getList(tcast=str):
    return [tcast(x) for x in input().strip().split(" ")]


def getItems(*tcast):
    return list(map(lambda f, x: f(x), tcast, getList()))


def getVal(tcast=str):
    return tcast(input().strip())


def getMatrix(r, tcast=str):
    return [getList(tcast) for row in range(r)]


# Math
def isOdd(n):
    return n & 1 > 0


def isEven(n):
    return not n & 1


def numDigits(n):
    return len(str(n)) - (1 if n < 0 else 0)


def _gcd(a, b):
    while b:  # is not zero
        a, b = b, a % b
    return a


def gcd(*xs):
    if type(xs[0]) == list:
        nums = xs[0]
    else:
        nums = list(xs)
    cur = nums[0]
    for n in nums[1:]:
        if 1 == cur:
            return cur
        cur = _gcd(cur, n)
    return cur


def _lcm(a, b):
    return (a // gcd(a, b)) * b


def lcm(*xs):
    if type(xs[0]) == list:
        nums = xs[0]
    else:
        nums = list(xs)
    cur = nums[0]
    for n in nums[1:]:
        cur = _lcm(cur, n)
    return cur


def primesUpto(n):
    isp = [True] * (1 + n)
    isp[0], isp[1] = False, False
    primes = []
    for i, x in enumerate(isp):  # for each number
        if x:  # found a prime
            primes.append(i)
            mults = i * i
            while mults <= n:
                isp[mults] = False
                mults += i
    return primes


def primeFactor(n):  # without a sieve
    factors = Counter()
    while not n & 1:
        factors[2] += 1
        n = n >> 1
    trynum = 3
    while trynum <= ceil(sqrt(n)):  # just in case
        while 0 == n % trynum:
            factors[trynum] += 1
            n //= trynum
        trynum = trynum + 2
    if n != 1:
        factors[n] += 1
    return factors


def isPrime(n):  # num -> boolean
    if not (n & 1 and n >= 2):
        return False
    else:
        trynum = 3
        limit = ceil(sqrt(n))
        while trynum < limit:
            if n % trynum == 0:
                return False
            trynum += 2
        else:
            return True


def nthFib(n):
    if not n <= 2:
        a, b = 1, 1
        while n > 2:
            a, b = b, a + b
            n -= 1
        return b
    else:
        return 1


# Iteration
def zipNWith(
    f, *x
):  # xs, ys, ... zs -> elementwise f -> os #return map(lambda *y: f(y), x) #list way: [f(y) for y in zip(*xs)]
    return (f(y) for y in zip(*x))


def zipWith(f, xs, ys):
    return (f(x, y) for x, y in zip(xs, ys))


def flatten(xs):
    return reduce(ops.concat, xs)


def quantify(pred, it):
    return sum(map(pred, it))


def dotproduct(xs, ys):
    return sum(map(ops.mul, xs, ys))


def adjpairs(it):
    a, b = tee(it)
    next(b, None)
    return list(zip(a, b))


def bipartition(pred, it):
    t, f = tee(it)
    return list(filter(pred, t)), filterfalse(pred, f)


def powerset(it):
    s = list(it)
    return chain.from_iterable(combos(s, r) for r in range(len(s) + 1))


def depProduct(bounds, f=lambda y: y + 1, g=lambda *x: tuple(x)):
    args, nbounds = [-1], len(bounds)
    while args:
        n = len(args)
        args[-1] += 1
        if args[-1] >= bounds[n - 1]:
            args.pop()
        elif n == nbounds:
            yield g(*args)
        else:
            if type(f) == list:
                _f = f[n]
            else:
                _f = f
            args.append(_f(args[-1]) - 1)


def revEnumerate(xs):
    n = len(xs) - 1
    for i, x in enumerate(reversed(xs)):
        yield (n - i, x)


"""
def shiftchar(c, offset):
    return c +
"""


# print(sys.getsizeof())


# Input

# Body

# Output
# n, m, a = getList(int)
# print(ceil(m/a) * ceil(n/a))
nrows = getVal(int)
mat = getMatrix(nrows, int)

if nrows == 1:
    print(1)
else:
    # locate
    for i, r in enumerate(mat):
        for j, c in enumerate(r):
            if c == 0:
                wantx, wanty = i, j
    assert mat[wantx][wanty] == 0
    example = 0 if wantx > 0 else 1
    target = sum(mat[example])
    # print(target)
    mystery = target - sum(mat[wantx])
    # print(mystery)
    mat[wantx][wanty] = mystery
    # perf cehcks

    def check(ri, ci, dr, dc):
        nonlocal nrows, mat
        r, c = ri, ci
        total = 0
        for t in range(nrows):
            total += mat[r][c]
            r, c = r + dr, c + dc

        return total

    vert, hor = (1, 0), (0, 1)
    diag1 = (1, 1)
    diag2 = (1, -1)
    for i in range(nrows):
        if check(i, 0, *hor) != target or check(0, i, *vert) != target:
            print(-1)
            break
    else:
        if check(0, 0, *diag1) == target and check(0, nrows - 1, *diag2) == target:
            print(mystery if mystery > 0 else -1)
        else:
            print(-1)
        # print('row', i, check(i, 0, *hor))
        # print('col', i, check(0, i, *vert))
