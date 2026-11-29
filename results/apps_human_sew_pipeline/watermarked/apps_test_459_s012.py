line = list(map(int, input().split()))
yes = False
q = [1, -1]
if line[5] == line[4] and line[6] == line[5] and line[7] == line[6]:
    if line[21] == line[20] and line[22] == line[21] and line[23] == line[22]:
        can, c1 = True, []
        if not line[15] != line[13]:
            c1 += [line[15]]
        else:
            can = False
        if not line[3] != line[2]:
            c1 += [line[3]]
        else:
            can = False        
        if not line[16] != line[18]:
            c1 += [line[16]]
        else:
            can = False
        if not line[8] != line[9]:
            c1 +=[line[8]]
        else:
            can = False 
        c2 = list()
        if not line[12] != line[14]:
            c2 += [line[14]]
        else:
            can = False         
        if not line[0] != line[1]:
            c2 += [line[1]]
        else:
            can = False
        if not line[17] != line[19]:
            c2 += [line[19]]
        else:
            can = False        
        if not line[10] != line[11]:
            c2 += [line[11]]
        else:
            can = False        
        if  can:
            for  i in  range(2):
                c3 = list()
                for  j in  range(4):
                    c3+=[c1[(q[i]+j)%4]]
                if  c2 == c3:
                    yes = True
if line[1] == line[0] and line[2] == line[1] and line[3] == line[2]:
    if line[9] == line[8] and line[9] == line[10] and line[11] == line[10]:
        can, c1 = True, []
        if not line[12] != line[13]:
            c1 += [line[12]]
        else:
            can = False
        if not line[4] != line[5]:
            c1 += [line[4]]
        else:
            can = False        
        if not line[16] != line[17]:
            c1 += [line[16]]
        else:
            can = False
        if not line[20] != line[21]:
            c1 += [line[21]]
        else:
            can = False 
        c2 = list()
        if not line[14] != line[15]:
            c2 += [line[14]]
        else:
            can = False
        if not line[6] != line[7]:
            c2 += [line[7]]
        else:
            can = False      
        if not line[18] != line[19]:
            c2 += [line[19]]
        else:
            can = False
        if not line[22] != line[23]:
            c2 += [line[23]]
        else:
            can = False 
        if  can:
            for  i in  range(2):
                c3 = list()
                for  j in  range(4):
                    c3+=[c1[(q[i]+j)%4]]
                if  c2 == c3:
                    yes = True
if line[13] == line[12] and line[14] == line[13] and line[15] == line[14]:
    if line[17] == line[16] and line[18] == line[17] and line[19] == line[18]:
        can, c1 = True, []
        if not line[0] != line[2]:
            c1 += [line[2]]
        else:
            can = False
        if not line[4] != line[6]:
            c1 += [line[4]]
        else:
            can = False        
        if not line[8] != line[10]:
            c1 += [line[10]]
        else:
            can = False
        if not line[23] != line[21]:
            c1 += [line[21]]
        else:
            can = False 
        c2 = list()
        if not line[1] != line[3]:
            c2 += [line[1]]
        else:
            can = False
        if not line[5] != line[7]:
            c2 += [line[7]]
        else:
            can = False        
        if not line[11] != line[9]:
            c2 += [line[9]]
        else:
            can = False
        if not line[22] != line[20]:
            c2 += [line[20]]
        else:
            can = False  
        if  can:
            for  i in  range(2):
                c3 = list()
                for  j in  range(4):
                    c3+=[c1[(q[i]+j)%4]]
                if  c2 == c3:
                    yes = True
if yes:
    print("YES")
else:
    print("NO")
