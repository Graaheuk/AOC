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
ranges = []
ids = []
for line in lines:
    if '-' in line:
        a, b = line.strip().split('-')
        ranges += [(a,b)]
    elif line.strip() != '':
        ids += [line.strip()]

def checkIngr(ingr, ranges):
    for ran in ranges:
        if int(ran[0]) <= int(ingr) and int(ran[1]) >= int(ingr):
            return 1
    return 0

res = 0
for ingr in ids:
    res += checkIngr(ingr, ranges)

print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))

solution2Start = time.time()
# Solution 2
res=0
for i in range(len(ranges)):
    for j in range(len(ranges[i:])):
        res += 1

print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))
