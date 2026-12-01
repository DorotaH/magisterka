S=str(input())

for i in range(0, 3):
    if  S[i+1] == S[i]:
        print('Bad')
        return
        
print('Good')