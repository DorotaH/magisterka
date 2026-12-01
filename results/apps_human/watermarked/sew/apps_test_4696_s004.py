# -*- coding: utf-8 -*-
 
a, b = map(int, input().split())
 
mul = b * a
 
if (mul % 2 == 0):
    result = 'Even'
else:
    result = 'Odd'
  
print(result)