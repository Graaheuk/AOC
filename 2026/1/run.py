from operator import contains
import time
import os
import sys

# Reading input
start = time.time()

file_path = os.path.dirname(sys.argv[0])
f = open(file_path + '/input.dat','r')
lines = f.readlines()
print(lines)
end = time.time()
print("Time to read the file : " + str(end - start))
solutionStart = time.time()
# Solution 1
dic = dict()
for line in lines:
    line = line.strip()
    if line in dic.keys():
        dic[line] += 1
    else:
        dic[line] = 1

items = dic.items()
sorted_items = sorted(items, key=lambda items:items[1], reverse=True)
print(sorted_items)
res = int(sorted_items[0][0]) * int(sorted_items[1][0]) * int(sorted_items[2][0])
print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))

solution2Start = time.time()
# Solution 2

res = int(sorted_items[-1][0]) * int(sorted_items[-2][0]) * int(sorted_items[-3][0])
print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))




