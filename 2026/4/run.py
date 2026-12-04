import time
import os
import sys

# Reading input
start = time.time()

file_path = os.path.dirname(sys.argv[0])
f = open(file_path + '/input.dat','r')
full = f.read()
f.close()
lines = full.split('\n')
end = time.time()
print("Time to read the file : " + str(end - start))
solutionStart = time.time()
# Solution 1


def match_pattern(pattern, word):
    if len(word) != len(pattern):
        pattern = pattern[:len(word)]
    for i in range(len(pattern)):
        if pattern[i] != '?' and word[i] != '?' and pattern[i] != word[i]:
            return False 
    return True
def do_shit(lines):
    res = 0
    for line in lines:
        dic = dict()
        for i in range(len(line)):
            if line[i] not in dic.keys():
                dic[line[i]] = [i]
            else:
                dic[line[i]].append(i)
        keys = dic.keys()
        if len(keys) == 1:
            res += 1
        elif len(keys) == 2 and "?" in keys:
            res += 1
        elif len(keys) == len(line) and not  "?" in keys:
            res += len(keys)
        else:
            pattern_size = len(keys) 
            if '?' in keys:
                dic.pop('?')
                pattern_size -= 1
            while pattern_size <= len(line):
                sets = dict()
                valid = True
                for k in keys:
                    sets[k] = set()
                    for index in dic[k]:
                        sets[k].add(index % pattern_size)
                k = list(sets.keys())
                for i in range(len(k)-1):
                    for j in range(i+1,len(k)):
                        if len(sets[k[i]].intersection(sets[k[j]])):
                            valid = False
                            break
                    if not valid:
                        break
                if valid:
                    res += pattern_size
                    break
                pattern_size += 1
    return res

print("Part 1 : ", do_shit(lines))
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))
solution2Start = time.time()
# Solution 2

lines = [full.replace('\n','')]
print("Part 2 : ", do_shit(lines))
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))