from cmath import sqrt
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


pos = dict()
for line in lines:
    if ' is at ' in line:
        l = line.strip().split(' is at ')
        init = l[0]
        l1 = l[1].split(',')
        left = l1[0]
        right = l1[1]
        pos[init] = (int(left), int(right))

while 'SHOVEL' not in pos.keys():
    for line in lines:
        if ' is between ' in line:
            l = line.strip().split(' is between ')
            init = l[0]
            l1 = l[1].split(' and ')
            left = l1[0]
            right = l1[1]
            if left in pos.keys() and right in pos.keys():
                pos[init] = ((pos[left][0]+pos[right][0])//2 , (pos[left][1]+pos[right][1])//2)

        elif ' from ' in line:
            l = line.strip().split(' is ')
            init = l[0]
            l1 = l[1].split(' from ')
            dist = l1[0].split(',')
            dest = l1[1]
            if dest in pos.keys():
                pos[init] = (pos[dest][0] + int(dist[0]), pos[dest][1] + int(dist[1]))

res = pos['SHOVEL']
print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))
solution2Start = time.time()

# Solution 2


# RGJJQQ is between VHV and HS
# BCDBRH is between HS and FSWQ


res = pos['X']
print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))