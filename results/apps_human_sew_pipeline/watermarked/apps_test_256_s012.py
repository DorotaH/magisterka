p1, p2 = list(map(int, input().split())), list(map(int, input().split()))
p3, p4 = list(map(int, input().split())), list(map(int, input().split()))

t1, score = [(p1[0],p2[1]), (p2[0],p1[1])], [0,0]
t2, t11 = [(p3[0],p4[1]), (p4[0],p3[1])], t1[0]
t12, t21 = t1[1], t2[0]
t22 = t2[1]
# if any team of t1 wins both game, then t1 wins
# if any both team loses to any of t2, t2 wins

if  t21[1] < t11[0] and  t22[1] < t11[0] and  t21[0] < t11[1] and  t22[0] <t11[1]:
    print("Team 1")
elif  t12[0] > t21[1] and t12[0] > t22[1] and t12[1] > t21[0] and t12[1] >t22[0]:
    print("Team 1")
elif  ((t21[1] > t11[0] and t21[0] > t11[1] ) or ( t22[1] > t11[0] and t22[0] > t11[1])) and ((t21[1] > t12[0] and t21[0] > t12[1] ) or ( t22[1] > t12[0] and t22[0] > t12[1])):
    print("Team 2")
else:
    print("Draw")






