import sys


def input(): return sys.stdin.readline().rstrip("\r\n")
def read_int_list(): return list(map(int, input().split()))
def read_int_tuple(): return tuple(map(int, input().split()))
def read_int(): return int(input())


from bisect import bisect_left
from collections import Counter, defaultdict, deque
from heapq import heapify, heappop, heappush
from itertools import chain, combinations, permutations, product
from math import factorial, gcd
from sys import stdout


def main():
	n = int(input())
	h = read_int_list()
	res = h[:]
	for i in range(n - 1):
		if 2 + res[i] <= res[i + 1]:
			res[i] += 1
			res[i + 1] -= 1

	print(*res)


main()
