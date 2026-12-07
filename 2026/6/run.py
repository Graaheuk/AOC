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

print(dic)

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

pos_coor = dict()
pos_id = dict()
x,y = 0,0
pos_coor[(x,y)] = corner[0]
pos_id[corner[0]] = (x,y)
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
                    pos_coor[(i+1,0)] = p
                    pos_id[p] = (i+1,0)
                    actual_tmp = [p]
                    done = True

    for visi in next.keys():
        visited.add(visi)
    actual = actual_tmp


top = list(pos_coor.keys())
visited = set()
for k in pos_id.keys():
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
                    pos_id[p] = (0,i+1)
                    pos_coor[(0,i+1)] = p
                    actual_tmp = [p]
                    done = True

    for visi in next.keys():
        visited.add(visi)
    actual = actual_tmp

for i in range(1, 2*int((len(dic.keys())**.5)//2)+1):
    for j in range(1, 2*int((len(dic.keys())**.5)//2)+1):
        if (i,j) not in list(pos_id.keys()):
            for v in dic[pos_coor[(i-1,j)]]:
                if v in dic[pos_coor[(i,j-1)]] and v not in pos_id.keys():
                    pos_id[v] = (i,j)
                    pos_coor[(i,j)] = v
                    visited.add(v)

print('1 -> ', pos_id['1'])
print('2 -> ', pos_id['2'])
print('3 -> ', pos_id['3'])

# TRANSPOSITION, ROTATION, TRANSLATION à faire sur la matrix pour match avec 
# 1-1675,1361             47,30         ('1', {'1361', '1675', '712', '1519'})    
# 2-1226,1058,561,856     29,59         ('2', {'1226', '856', '561', '1058'})
# 3-1488                  56,35         ('3', {'392', '56', '663', '1488'})

# 2026-146,724            13,11

wanted = dict()
for i in dic.items():
    if i[0] == '1':
        wanted['1'] = (47,30)   #27,36
    if i[0] == '2':
        wanted['2'] = (29,59)   #9,7
    if i[0] == '3':
        wanted['3'] = (56,35)   #36,31

dx = wanted['1'][0] - pos_id['1'][0]
dy = wanted['1'][1] - pos_id['1'][1]

print('dx=', dx, ', dy=', dy)

matrix = []
for i in range(2*int((len(dic.keys())**.5)//2)+1):
    line = []
    for j in range(2*int((len(dic.keys())**.5)//2)+1):
        line += [0]
    matrix += [line]

for k in pos_id.items():
    matrix[k[1][0]][k[1][1]] = k[0]

print(pos_id)

res = pos_id['2026']
print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))