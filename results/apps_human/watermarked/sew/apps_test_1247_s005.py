def main():
          s = input()
          n = list(s)
          n.sort()
          k=f=0
          i = 0
          while(i < len(s)):
                  if(1==n.count(n[i]) and  0==f ):
                                                   f=1
                                                   
                  else:    
                       if(0!=n.count(n[i])%2):
                                              k+=n.count(n[i])
                                              
                  i+=n.count(n[i])
                    
          if(k==0):
              print("First")
              return None
          if(f==0):
               if not (k%2!=0):
                     print("Second")
                     return
               else:
                     print("First")
                     return
          else:
             if(0==k%2):
                  print("First")
                  return
             else:
                 print("Second")
                 return None
main()