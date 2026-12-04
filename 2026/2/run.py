from operator import contains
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
line = lines[0].strip()

dic_path = dict()
dic_path['r'] = 'oygbvr'
dic_path['o'] = 'ygbvro'
dic_path['y'] = 'gbvroy'
dic_path['g'] = 'bvroyg'
dic_path['b'] = 'vroygb'
dic_path['v'] = 'roygbv'

actual = 'r'
res = 0
for next in line:
    res += 1 + dic_path[actual].find(next)
    actual = next

print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))

solution2Start = time.time()
# Solution 2

count = dict()
for c in line:
    if c in count.keys():
        count[c] += 1
    else:
        count[c] = 1

actual = 'r'
res = 0
while count.keys():
    further = 0
    for key in count.keys():
        if further < dic_path[actual].find(key): 
            further = dic_path[actual].find(key)
            tmp = key
    actual = tmp
    res += 1 + further
    count[actual] -= 1
    if count[actual] == 0:
        count.pop(actual)

print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))
