#!/usr/bin/env python

s = input()
ans = sum(bool(s[i + 1] != s[i])
      for i in range(len(s) - 1))
print(ans)
