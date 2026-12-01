# coding: utf-8
# Your code here!
import sys

read = sys.stdin.read
readline = sys.stdin.readline

# xs,ys,xt,yt = map(int,readline().split())

s = input()

if not ((s[0] == s[-1]) + len(s)) & 1:
    print("Second")
else:
    print("First")
