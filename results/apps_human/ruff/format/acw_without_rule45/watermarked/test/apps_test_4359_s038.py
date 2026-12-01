foods = [int(input()) for _ in range(5)]
loss = 5 * [0]
for i in range(5):
    if int(str(foods[i])[-1]) % 10 == 0:
        loss[i] = 0
    else:
        loss[i] = abs(10 - int(str(foods[i])[-1]))

lind = loss.index(max(loss))
lmax = foods[lind]
del foods[lind], loss[lind]
foods = [loss[i] + foods[i] for i in range(4)]
print((sum(foods) + lmax))
