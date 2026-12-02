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
beamIndex = [lines[0].find('S')]
for i in range(1,len(lines)):
    newBeamIndex = set()
    for j in range(len(beamIndex)):
        if lines[i][beamIndex[j]]=='^':
            res += 1
            newBeamIndex.add(beamIndex[j]-1)
            newBeamIndex.add(beamIndex[j]+1)
        else:
            newBeamIndex.add(beamIndex[j])
    beamIndex = list(newBeamIndex)

print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))

solution2Start = time.time()
# Solution 2
res = 0
beamIndex = [lines[0].find('S')]
for i in range(1,len(lines)):
    newBeamIndex = set()
    for j in range(len(beamIndex)):
        if lines[i][beamIndex[j]]=='^':
            res += 2
            newBeamIndex.add(beamIndex[j]-1)
            newBeamIndex.add(beamIndex[j]+1)
        else:
            newBeamIndex.add(beamIndex[j])
    beamIndex = list(newBeamIndex)

print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))
