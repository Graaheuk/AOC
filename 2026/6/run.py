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


dic = dict()
for line in lines:
    line = line.strip().split('-')
    arr = line[1].split(',')
    if line[0] not in dic.keys():
        dic[line[0]] = set()
    for a in arr:
        dic[line[0]].add(a)
        if a not in dic.keys():
            dic[a] = set()
        dic[a].add(line[0])

for value in dic.items():
    if len(value[1]) == 2:
        corner = value

actual = [corner[0]]
visited = set()
visited.add(corner[0])
for i in range(2*int((len(dic.keys())**.5)//2)):
    next = dict()
    for point in actual:
        for p in dic[point]:
            if p not in visited:
                if p not in next.keys():
                    next[p] = 0
                next[p] += 1
    for visi in next.keys():
        visited.add(visi)
    if i%2 == 0:
        actual = list(next.keys())
    else:
        for v in next.items():
            if v[1] == 2:
                actual = [v[0]]

items = next.items()
s = sorted(items, key=lambda items:items[1], reverse=True)
res = s[0][0]

print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))
solution2Start = time.time()
# Solution 2

# 1-1675,1361             47,30         ('1', {'1361', '1675', '712', '1519'})    
# 3-1488                  56,35         ('3', {'392', '56', '663', '1488'})
# 2-1226,1058,561,856     29,59         ('2', {'1226', '856', '561', '1058'})

# 2026-146,724

wanted = dict()
for i in dic.items():
    if i[0] == '1':
        wanted['1'] = (47,30)
    if i[0] == '2':
        wanted['2'] = (29,59)
    if i[0] == '3':
        wanted['3'] = (56,35)




pos = dict()
x,y = 0,0
pos[corner[0]] = (x,y)
next = corner[1]
actual = [corner[0]]
visited = set()
visited.add(corner[0])
for i in range(2*int((len(dic.keys())**.5)//2)):
    next = dict()
    for point in actual:
        done = False
        for p in dic[point]:
            if p not in visited:
                if p not in next.keys():
                    next[p] = 0
                next[p] += 1
                if len(dic[p]) <= 3 and not done:
                    pos[p] = (i+1,0)
                    actual_tmp = [p]
                    done = True

    for visi in next.keys():
        visited.add(visi)
    actual = actual_tmp


top = list(pos.keys())
visited = set()
for k in pos.keys():
    visited.add(k)
actual = [corner[0]]
for i in range(2*int((len(dic.keys())**.5)//2)):
    next = dict()
    for point in actual:
        done = False
        for p in dic[point]:
            if p not in visited:
                if p not in next.keys():
                    next[p] = 0
                next[p] += 1
                if len(dic[p]) <= 3 and not done:
                    pos[p] = (0,i+1)
                    actual_tmp = [p]
                    done = True

    for visi in next.keys():
        visited.add(visi)
    actual = actual_tmp


for i in range(1, 2*int((len(dic.keys())**.5)//2)):
    for item in top:
        if pos[item][0]==i:
            actual = [item]
            for j in range(2*int((len(dic.keys())**.5)//2)):
                next = dict()
                for point in actual:
                    done = False
                    for p in dic[point]:
                        if p not in visited:
                            if p not in next.keys():
                                next[p] = 0
                            next[p] += 1
                            c = 0
                            for tmp in dic[p]:
                                if tmp in visited:
                                    c += 1
                            if c < 3 and not done:
                                pos[p] = (i,j+1)
                                actual_tmp = [p]
                                done = True
                for visi in next.keys():
                    visited.add(visi)
                    actual = actual_tmp
print(pos)


# TRANSPOSITION, ROTATION, TRANSLATION à faire sur la matrix
res = pos['2026']
print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))