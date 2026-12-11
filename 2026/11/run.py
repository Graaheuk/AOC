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

acc = 2026

for line in lines:
    line = line.strip().split(' ')
    if len(line) == 9:
        if line[7] == '>':
            if acc <= int(line[8]):
                continue
        elif line[7] == '<':
            if acc >= int(line[8]):
                continue
    if line[3] == '-':
        acc = int(line[2]) - acc
    elif line[3] == '+':
        acc += int(line[4])

print("Part 1 : ", acc)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))
solution2Start = time.time()
# Solution 2

ranges = [(2026,2026)]
for line in reversed(lines):
    line = line.strip().split(' ')
    cur = ranges
    ranges = []
    for debut, fin in cur:
        if len(line) == 9:
            threshold = int(line[8])
            comp = line[7]
            if comp == '<':
                if debut >= threshold:
                    ranges.append([debut, fin])
                elif fin >= threshold:
                    ranges.append([threshold, fin])
            elif comp == '>':
                if fin <= threshold:
                    ranges.append([debut, fin])
                elif debut <= threshold:
                    ranges.append([debut, threshold])

        if line[3] == '-':
            arg = int(line[2])
            debut, fin = arg-fin, arg-debut
        elif line[3] == '+':
            arg = int(line[4])
            debut -= arg
            fin -= arg

        if len(line) == 9:
            if comp == '<':
                if fin < threshold:
                    ranges.append([debut, fin])
                elif debut < threshold:
                    ranges.append([debut, threshold-1])
            elif comp == '>':
                if debut > threshold:
                    ranges.append([debut, fin])
                elif fin > threshold:
                    ranges.append([threshold+1, fin])
        else:
            ranges.append([debut, fin])

    ranges.sort()
    i = 1
    while i < len(ranges):
        if ranges[i-1][1] + 1 >= ranges[i][0]:
            ranges[i-1][1] = max(ranges[i-1][1], ranges.pop(i)[1])
        else:
            i += 1

res = sum(fin-debut+1 for debut, fin in ranges)
print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))