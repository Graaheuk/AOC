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
total = 50
for line in lines:
    if line[0]=='R':
        total += int(line[1:])
    else:  
        total -= int(line[1:])
    total = total % 100
    if total == 0:
        res += 1

print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))

solution2Start = time.time()
# Solution 2


####
res = 0
total = 50
for line in lines:
    if line[0]=='R':
        total += int(line[1:])
        if total >= 100:
            res += total // 100
    else:  
        total -= int(line[1:])
        if total < 0:
            res -= total // 100
    total = total % 100

####
def trans(total):
    return (100 - total) % 100

res = 0
total = 50
for line in lines:
    if line[0]=='L':
        trans(total)
    total += int(line[1:])
    if total >= 100:
        res += total // 100
    total = total % 100
    if line[0]=='L':
        trans(total)

print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))
