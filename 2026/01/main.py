import math

all_ids = {}

# O(n) running time (goes through every ID):

with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        current_id = line.strip()
        if current_id in all_ids:
            all_ids[current_id] += 1    
        else:
            all_ids[current_id] = 0

# running time depends on sorting algorithm used:

sorted_ids = sorted(all_ids.items(), key=lambda item: item[1])
common_ids = [int(item[0]) for item in sorted_ids[-3:]]

print("PART 1:")
print(sorted_ids)
print(common_ids)
print(math.prod(common_ids))

rare_ids = [int(item[0]) for item in sorted_ids[:3]]

print("\nPART 2:")
print(rare_ids)
print(math.prod(rare_ids))