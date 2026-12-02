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
DIR = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]

def count_around(lines, x, y):
    count = 0
    for a,b in DIR:
        if x+a>=0 and x+a < len(lines) and y+b>=0 and y+b<len(lines) and lines[x+a][y+b]=='@':
            count +=1
    return count

res = 0
for i in range(len(lines)):
    for j in range(len(lines[i].strip())):
        if lines[i][j]=='@' and count_around(lines,i,j) < 4:
            res += 1


print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))

solution2Start = time.time()
# Solution 2

res = 0
hasChanged = True
while hasChanged:
    newLines = []
    hasChanged = False
    for i in range(len(lines)):
        newLine = ''
        for j in range(len(lines[i].strip())):
            if lines[i][j]=='.':
                newLine += '.'
            elif lines[i][j]=='@' and count_around(lines,i,j) < 4:
                res += 1
                newLine += '.'
                hasChanged = True
            else:
                newLine += '@'
        newLines.append(newLine)
    lines = newLines

print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))
