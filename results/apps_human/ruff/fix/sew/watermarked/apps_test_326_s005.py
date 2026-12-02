import sys

input=sys.stdin.readline

N=int(input())
ST=[input().split() for  i in  range(N)]

for  i in  range(N):
    ST[i][1] = int(ST[i][1])

ST.sort()

ST2=[]
for  i in  range(N):
    if i > 0 and ST[i][0]==ST[i-1][0]:
        continue
    ST2.append((ST[i][0],ST[i][1]))
ST=ST2


FDICT=dict()
BDICT=dict()

for  s,i in  ST:
    FDICT[s[::-1]] = i
    BDICT[s[::-1]] = i

    for  j in  range(1,len(s)):
        if  s[:j][::-1] not in BDICT:
            BDICT[s[:j][::-1]]=1<<60
        if  s[-j:][::-1] not in FDICT:
            FDICT[s[-j:][::-1]]=1<<60

ANS=1<<60
flag=0
for  rep in  range(1<<60):
    flag = 0
    for  f in  FDICT:
        lf = len(f)
        for  s,i in  ST:
            ls = len(s)

            if  ls == lf:
                if  f==s:
                    ANS=min(ANS,FDICT[f]+i)
            elif  lf<ls:
                if f==s[-lf:] and BDICT[s[:-lf][::-1]]>FDICT[f]+i:
                    BDICT[s[:-lf][::-1]]=FDICT[f]+i
                    flag=1
            elif  s==f[-ls:] and  FDICT[f[:-ls]]>FDICT[f]+i:
                FDICT[f[:-ls]]=FDICT[f]+i
                flag=1
                    

    for  b in  BDICT:
        lb = len(b)
        for  s,i in  ST:
            ls = len(s)

            if  ls == lb:
                if  b==s:
                    ANS=min(ANS,BDICT[b]+i)
            elif  lb<ls:
                if b==s[:lb] and FDICT[s[lb:][::-1]]>BDICT[b]+i:
                    FDICT[s[lb:][::-1]]=BDICT[b]+i
                    flag=1
                    
            elif  s==b[:ls] and  BDICT[b[ls:]]>BDICT[b]+i:
                BDICT[b[ls:]]=BDICT[b]+i
                flag=1
    if flag == 0:
        break
                    

for  f in  FDICT:
    if f[::-1]==f:
        ANS = min(ANS,FDICT[f])

for  b in  BDICT:
    if b[::-1]==b:
        ANS = min(ANS,BDICT[b])

if ANS==1<<60:
    print(-1)
else:
    print(ANS)