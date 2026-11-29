s = input()
isp = 1
onl = 1
for i in range(len(s)):
    if  (i > 0 and  s[i]!=s[i-1]):
        onl=0
    if  (s[len(s)-i-1]!=s[i]):
        isp=0
if not (not isp):
    if (onl):
        print(0)
    else:
        print(len(s)-1)
else:
    print(len(s))
    


            
        
    
    
    
    
        
    
    
    

    
    
   

