N, K, Q=list(map(int,input().split()))

if Q < K:
	for i in range(N):
		print("Yes")
	return

T, t = [0 for i in range(N)], Q - K

for  i in  range(Q):
    a=int(input())
    T[a-1]+=1

for  i in  range(N):
    if  t < T[i]:
         print("Yes")
    else:
        print("No")
