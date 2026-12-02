from operator import index
import time
import os
import sys

# Reading input
start = time.time()

file_path = os.path.dirname(sys.argv[0])
f = open(file_path + '/input.dat','r')
lines = f.readlines()
end = time.time()
print("Time to read the file : " + str(end - start))
solutionStart = time.time()
# Solution 1
res = 0
op1 = list(filter(None, lines[0].strip().split(' ')))
op2 = list(filter(None, lines[1].strip().split(' ')))
op3 = list(filter(None, lines[2].strip().split(' ')))
op4 = list(filter(None, lines[3].strip().split(' ')))
op = list(filter(None, lines[4].strip().split(' ')))
tmpres = []
for i in range(len(op)):
    if op[i] == '+':
        tmpres += [int(op1[i])+int(op2[i])+int(op3[i])+int(op4[i])]
    elif op[i] == '*':
        tmpres += [int(op1[i])*int(op2[i])*int(op3[i])*int(op4[i])]

for n in tmpres:
    res += n


print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))

solution2Start = time.time()
# Solution 2
def getNum(lines, i):
    return (lines[0][i]+lines[1][i]+lines[2][i]+lines[3][i]).strip()

res = 0
for i in range(len(lines[4])):
    if lines[4][i] == '+':
        j = i
        num = getNum(lines, j)
        nums = [num]
        while num != '':
            j += 1
            num = getNum(lines, j)
            nums.append(num)
        tmpres = 0
        for n in list(filter(None, nums)):
            tmpres += int(n)
        res += tmpres
    elif lines[4][i] == '*':
        j = i
        num = getNum(lines, j)
        nums = [num]
        while num != '':
            j += 1
            num = getNum(lines, j)
            nums.append(num)

        tmpres = 1 
        for n in list(filter(None, nums)):
            tmpres = tmpres * int(n)
        res += tmpres


print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))
