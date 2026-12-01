#!/usr/bin/env python
# coding: utf-8

# In[32]:


import numpy as np


# In[22]:


N, A = int(input()), list(map(int, input().split()))


# In[41]:


a = np.array(A)
b = a - np.arange(1,1+N)
c = np.median(b)
d = abs(b - c).sum()
print((int(d)))


# In[ ]:




