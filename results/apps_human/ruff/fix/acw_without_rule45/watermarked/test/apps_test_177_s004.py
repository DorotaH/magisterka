from sys import stdin

#stdin = open('input.txt','r')




I = stdin.readline


s = [str(i) for i in range(1, 10000)]
s = "".join(s)

n = int(I())
print(s[n - 1])
