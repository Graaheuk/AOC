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

def apply_button(value, button:str):
    if len(button) == 3:
        if value == 0:
            value = button[1]
        else:
            value = str(value) + button[1]
    elif '->' in button:
        value = str(value).replace(button[1],button[4])
    elif '*' in button:
        value = value * int(button[2])
    elif '/' in button:
        value = value // int(button[2])
    elif 'bksp' in button:
        if len(str(value)) == 1:
            value = 0
        else:
            value = str(value)[:len(str(value))-1]
    elif 'oct' in button:
        value = int(oct(int(value))[2:])
    return int(value)

results1 = set()
buttons = lines[0].split(" ")
for b in buttons:
    results1.add(apply_button(0, b))

results2 = set()
for v in results1:
    for b in buttons:
        results2.add(apply_button(v, b))

results3 = set()
for v in results2:
    for b in buttons:
        results3.add(apply_button(v, b))

res = 0
total = results1.union(results2).union(results3)
res = sum(total)

print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))
solution2Start = time.time()
# Solution 2

while True:
    all = set()
    for v in total:
        for b in buttons:
            nv = apply_button(v, b)
            if nv < 10000:
                all.add(nv)
    if all.issubset(total):
        break
    total = total.union(all)

res = sum(total)

print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))