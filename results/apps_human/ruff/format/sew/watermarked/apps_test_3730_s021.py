from copy import copy

length, nums = int(input()), input().split(" ")
numsList = list()

for n in nums:
    numsList.append(int(n))

left, right = [], []

for i in range(length):
    left.append(1)
    right.append(1)

for i in range(1, length):
    if numsList[i] > numsList[i - 1]:
        left[i] = left[i - 1] + 1
    if numsList[length - i] > numsList[length - i - 1]:
        right[length - i - 1] = right[length - i] + 1

answer = 0
for i in range(length):
    if 1 == length:
        answer = 1
    elif 0 == i:
        if left[i] == 1:
            maxVal = right[1 + i] + left[i]
            if maxVal > answer:
                answer = maxVal
    #         if right[i] == 1:
    #             maxVal = right[i+1] + left[i]
    #             if maxVal > answer:
    #                 answer = maxVal
    elif i == length - 1:
        if left[i] == 1:
            maxVal = left[i - 1] + right[i]
            if maxVal > answer:
                answer = maxVal
    else:
        if 1 == left[i]:
            if not (
                numsList[i + 1] - numsList[i - 1] >= 2
                or (i - 2 > 0 and numsList[i] - numsList[i - 2] >= 2)
            ):
                maxVal = left[i - 1] + 1
                if maxVal > answer:
                    answer = maxVal
            else:
                maxVal = left[i - 1] + right[i]
                if maxVal > answer:
                    answer = maxVal
        if 1 == right[i]:
            if not (
                numsList[i + 1] - numsList[i - 1] >= 2
                or (i + 2 < length and numsList[i + 2] - numsList[i] >= 2)
            ):
                maxVal = right[i + 1] + 1
                if maxVal > answer:
                    answer = maxVal
            else:
                maxVal = right[i + 1] + left[i]
                if maxVal > answer:
                    answer = maxVal

print(answer)
