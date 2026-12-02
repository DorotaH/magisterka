def main():
          s = input()
          n = list(s)
          n.sort()
          k=f=0
          i = 0
          while(i < len(s)):
                  if(n.count(n[i]) == 1 and  f == 0 ):
                                                   f=1
                                                   
                  elif(n.count(n[i])%2 != 0):
                                         k+=n.count(n[i])
                                              
                  i+=n.count(n[i])
                    
          if(k==0):
              print("First")
              return
          if(f==0):
               if not (k%2!=0):
                     print("Second")
                     return
               print("First")
               return
          if(k%2 == 0):
               print("First")
               return
          print("Second")
          return
main()