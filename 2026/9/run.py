from math import floor, sqrt
import time
import os
import sys

# Reading input
start = time.time()
file_path = os.path.dirname(sys.argv[0])
f = open(file_path + '/input.dat','r')
red = f.readlines()
end = time.time()
print("Time to read the file : " + str(end - start))
solutionStart = time.time()
# Solution 1
lines = []
for i in range(len(red)):
    lines += [red[i].strip()]

# corners
lines[0] = 'F' + lines[0][1:]
lines[0] = lines[0][:-1] + '7'
lines[-1] = 'L' + lines[-1][1:]
lines[-1] = lines[-1][:-1] + 'J'

LEFT = ['-', '7', 'J']
RIGHT = ['-', 'F', 'L']
UP = ['|', 'J', 'L']
DOWN = ['|', 'F', '7']
NOT_LEFT = ['|', 'F', 'L', '#']
NOT_RIGHT = ['|', 'J', '7', '#']
NOT_UP = ['-', 'F', '7', '#']
NOT_DOWN = ['-', 'J', 'L', '#']

def find_char(grid, i, j):
    if i == 0:
        if (grid[i][j-1] in RIGHT and grid[i][j+1] in LEFT) or grid[i+1][j] in NOT_UP:
            return '-'
        if (grid[i+1][j] in UP and grid[i][j-1] in RIGHT) or grid[i][j+1] in NOT_LEFT:
            return '7'
        if (grid[i+1][j] in UP and grid[i][j+1] in LEFT) or grid[i][j-1] in NOT_RIGHT:
            return 'F'
    elif i == len(grid)-1:
        if (grid[i][j-1] in RIGHT and grid[i][j+1] in LEFT) or grid[i-1][j] in NOT_DOWN:
            return '-'
        if (grid[i-1][j] in DOWN and grid[i][j+1] in LEFT) or grid[i][j-1] in NOT_RIGHT:
            return 'L'
        if (grid[i-1][j] in DOWN and grid[i][j-1] in RIGHT) or grid[i][j+1] in NOT_LEFT:
            return 'J'
    elif j == 0:
        if (grid[i-1][j] in DOWN and grid[i+1][j] in UP) or grid[i][j+1] in NOT_LEFT:
            return '|'
        if (grid[i+1][j] in UP and grid[i][j+1] in LEFT) or grid[i-1][j] in NOT_DOWN:
            return 'F'
        if (grid[i-1][j] in DOWN and grid[i][j+1] in LEFT) or grid[i+1][j] in NOT_UP:
            return 'L'
    elif j == len(grid)-1:
        if (grid[i-1][j] in DOWN and grid[i+1][j] in UP) or grid[i][j-1] in NOT_RIGHT:
            return '|'
        if (grid[i+1][j] in UP and grid[i][j-1] in RIGHT) or grid[i-1][j] in NOT_DOWN:
            return '7'
        if (grid[i-1][j] in DOWN and grid[i][j-1] in RIGHT) or grid[i+1][j] in NOT_UP:
            return 'J'
    else:
        if (grid[i][j-1] in RIGHT and grid[i][j+1] in LEFT) or (grid[i+1][j] in NOT_UP and grid[i-1][j] in NOT_DOWN):
            return '-'
        if (grid[i-1][j] in DOWN and grid[i+1][j] in UP) or (grid[i][j-1] in NOT_RIGHT and grid[i][j+1] in NOT_LEFT):
            return '|'
        if (grid[i+1][j] in UP and grid[i][j-1] in RIGHT) or (grid[i-1][j] in NOT_DOWN and grid[i][j+1] in NOT_LEFT):
            return '7'
        if (grid[i+1][j] in UP and grid[i][j+1] in LEFT) or (grid[i-1][j] in NOT_DOWN and grid[i][j-1] in NOT_RIGHT):
            return 'F'
        if (grid[i-1][j] in DOWN and grid[i][j+1] in LEFT) or (grid[i+1][j] in NOT_UP and grid[i][j-1] in NOT_RIGHT):
            return 'L'
        if (grid[i-1][j] in DOWN and grid[i][j-1] in RIGHT) or (grid[i+1][j] in NOT_UP and grid[i][j+1] in NOT_LEFT):
            return 'J'
    return '.'

def find_all_possible(grid):
    size = len(grid)
    for i in range(size):
        for j in range(size):
            if grid[i][j] == '.':
                if j < size - 1:
                    grid[i] = grid[i][:j] + find_char(grid, i, j) + grid[i][j + 1:]
                else:
                    grid[i] = grid[i][:j] + find_char(grid, i, j)
    return grid


for i in range(20):
    for line in lines:
        print(line)
    print(' ')
    lines = find_all_possible(lines)
    

price = dict()
price['|'] = 2
price['-'] = 3
price['F'] = 5
price['7'] = 7
price['L'] = 11
price['J'] = 13

res = 0
for i in range(len(lines)):
    for j in range(len(lines[i])):
        if lines[i][j] not in ['.', '#']:
            res += price[lines[i][j]] * (1 + i + j * 1000)

print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))
solution2Start = time.time()
# Solution 2

print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))