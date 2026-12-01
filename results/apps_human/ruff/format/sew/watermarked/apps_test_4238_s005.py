N = input()
List = [N[i] for i in range(len(N))]
ans = 0
for i in range(len(List)):
    ans += int(List[i])
    ans %= 9
if not ans % 9 == 0:
    print("No")
else:
    print("Yes")
