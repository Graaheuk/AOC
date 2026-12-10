from math import floor, sqrt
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
seed = lines[0].strip().split(': ')[1]
start = int(lines[1].split(': ')[1])
p_len = int(lines[2].split(': ')[1])

full_seed = seed[::]
step = 1
while len(full_seed) < start + p_len:
    full_seed += full_seed[step-1: (step*2)-1][::-1]
    step += 1

res = full_seed[start - 1 : start + p_len - 1]

print("Part 1 : ", res)
end = time.time()
print("Solution 1 time : " + str(end - solutionStart))
solution2Start = time.time()
# Solution 2
start += 100000000000000

def get_char_at(x: int, seed: str) -> str:
    seed_len = len(seed)
    while x >= seed_len:
        d = x - seed_len
        k = floor((1 + sqrt(1 + 8 * d)) / 2)
        block_start = seed_len + (k - 1) * k // 2
        offset = x - block_start
        x = (k - 1) + (k - 1 - offset)
    return seed[x]

res = "".join(get_char_at(i, seed) for i in range(start - 1, start - 1 + p_len))

print("Part 2 : ", res)
end = time.time()
print("Solution 2 time : " + str(end - solution2Start))
print("Total time : " + str(end - start))