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
for line in lines:
    l = line.strip()
    first = 0
    ind = 0
    for i in range(len(l)-1):
        if first < int(l[i]):
            first = int(l[i])
            ind = i
            
    second = 0
    for j in range(ind+1, len(l)):
        if second < int(l[j]):
            second = int(l[j])

    res += first * 10 + second

print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))

solution2Start = time.time()
# Solution 2


print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))
