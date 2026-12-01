import math
import sys
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict, deque
from functools import lru_cache, reduce
from heapq import heapify, heappop, heappush
from itertools import accumulate, product
from operator import add, itemgetter, mul
from typing import Dict, List, Optional, Set, Tuple


def main():
	n, m = map(int, input().split())

	for _ in range(n):
		a = list(map(int, input().split()))

		left = [a[0]]
		left.extend(max(left[-1], a[i]) for i in range(1, m))
		right = [a[m - 1]]
		right.extend(max(right[-1], a[i]) for i in range(m - 2, -1, -1))
		for j in range(m):
			print(max(left[j], right[j]), end=' ')
		print()


if __name__ == '__main__':
	main()
