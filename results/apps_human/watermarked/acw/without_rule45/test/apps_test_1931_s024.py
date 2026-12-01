from sys import stdin, stdout                           #
import math                                            #
import heapq                                           #
                                                       #
t = 1                                                  #


def aint():                                            #
	return int(input().strip())                        #


def lint():                                            #
	return list(map(int, input().split()))              #


def fint():                                            #
	return list(map(int, stdin.readline().split()))     #


                                                       #	
########################################################
from bisect import bisect_right
s = [2]
s.extend(s[-1] + h * 3 - 1 for h in range(2, 40000))


def main():
	n = aint()
	ans = 0
	while 2 <= n:
		i = bisect_right(s, n)
		#print(i,s[i],n)
		n -= s[i - 1]
		ans += 1
	print(ans)
	#solve


t = int(input())

########################################################
for _ in range(t):
	#print("Case #"+str(i+1)+":",end=" ")		       #
	main()                                             #
