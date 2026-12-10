from cmath import sqrt
import time
import os
import sys

# Reading input
start = time.time()
file_path = os.path.dirname(sys.argv[0])
f = open(file_path + '/input.dat','r')
lines_tmp = f.readlines()
end = time.time()
print("Time to read the file : " + str(end - start))
solutionStart = time.time()
# Solution 1

UP, DOWN, LEFT, RIGHT = (-1,0), (1,0), (0,-1), (0,1)
dir = (DOWN, RIGHT, LEFT, UP)
lines = []
for line in lines_tmp:
    lines += [line.strip()] 

def do_shit(i,j):
    shit = 0
    visited = set()
    visited.add((i,j))
    next = {(i, j):0}
    while lines[i][j] != 'S':
        next_tmp = {}
        for p in next.keys():
            for d in dir:
                if (p[0] + d[0], p[1] + d[1]) not in visited and lines[p[0] + d[0]][p[1] + d[1]] in {'.', 'S'}:
                    if lines[p[0] + d[0]][p[1] + d[1]] == 'S':
                        shit = next[p] + 1
                    next_tmp[(p[0] + d[0], p[1] + d[1])] = next[p] + 1
                if shit:
                    break
            if shit:
                break
            visited.add(p)
        if shit:
            break
        next = next_tmp
    return shit

def do_line(i):
    r = 0
    for j in range(len(lines[i])):
        if lines[i][j] == '@':
            r += do_shit(i, j)
    return r

res = 1
for i in range(len(lines)):
    if '@' in lines[i]:
        res *= do_line(i)

print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))
solution2Start = time.time()
# Solution 2

def do_all_line(i):
    r = set()
    step = 0
    for j in range(len(lines[i])):
        if lines[i][j] == '@':
            r.add((i, j))
    return step

res = 1
for i in range(len(lines)):
    if '@' in lines[i]:
        res *= do_all_line(i)
        
print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))

# DDDDRRRR
# RRRRDDDD
# DDDDRRUURRDD

# DDRRRRDDLLDRDRRR

