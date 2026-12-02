from operator import index
import time
import os
import sys
from math import sqrt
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

def distance(a,b):
    return ((int(a[0]) - int(b[0]))**2 + (int(a[1]) - int(b[1]))**2 + (int(a[2]) - int(b[2]))**2)**0.5

points = []
for line in lines:
    points.append(line.strip().split(','))

p = 0
circuits = []
while points != []:
    initPoint = points[0]
    tmpCircuits = [points[0]]
    nextPoint = 0
    minDist = 0
    while nextPoint != initPoint:
        for i in range(len(points)):
            dist = distance(initPoint, points[i]) 
            if minDist == 0 or dist < minDist:
                dist = minDist
                nextId = i
        nextPoint = points[nextId]
        tmpCircuits += [nextPoint]
        points = points[:nextId] + points[nextId+1:]
    circuits += [tmpCircuits]

print(circuits)
print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))

solution2Start = time.time()
# Solution 2
res = 0


print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))
