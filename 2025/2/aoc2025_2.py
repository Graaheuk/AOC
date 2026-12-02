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
line = lines[0]
ranges = line.split(',')
for r in ranges:
    a,b = r.split('-')
    for i in range(int(a), int(b)+1):
        if str(i)[:(len(str(i))//2)]==str(i)[(len(str(i))//2):]:
            res += i

print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))

solution2Start = time.time()
# Solution 2
res = 0

line = lines[0]
ranges = line.split(',')
dic = {}

def isLol(number):
    for l in range(1,6):
        return False
    return False

for r in ranges:
    a,b = r.split('-')
    for i in range(int(a), int(b)+1):
        if isLol(i):
            res += i

print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))
