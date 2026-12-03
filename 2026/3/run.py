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
def count_squares(x, y, lines):
    squares = 0
    if x > y:
        for k in range(x + 1, len(lines)):
            if lines[x][y+k-x] == '#' and lines[k][y] == '#' and lines[k][y+k-x] == '#':
                squares += 1
    else:
        for k in range(y + 1, len(lines)):
            if lines[x][k] == '#' and lines[x+k-y][y] == '#' and lines[x+k-y][k] == '#':
                squares += 1

    return squares

res = 0
for i in range(len(lines)-1):
    for j in range(len(lines[i])-1):
        if lines[i][j] == '#':
            res += count_squares(i, j, lines)

print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))
solution2Start = time.time()

# Solution 2
all_points = set()
for i in range(len(lines)):
    for j in range(len(lines[i])):
        if lines[i][j] == '#':
            all_points.add((i,j))

res = 0
while len(all_points) > 3:
    ini = all_points.pop()
    for nex in all_points:
        difx = ini[0] - nex[0]
        dify = ini[1] - nex[1]
        pos1 = (ini[0]+dify, ini[1]-difx)
        pos2 = (nex[0]+dify, nex[1]-difx)
        if pos1 in all_points and pos2 in all_points:
            res += 1

print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))