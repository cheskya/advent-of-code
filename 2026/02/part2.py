# part 2
# input.txt describes the program of the robot

def get_distance(prev_idx, next_idx):
    if next_idx > prev_idx:
        return next_idx - prev_idx
    elif next_idx <= prev_idx:
        return (waypoints_len - prev_idx) + next_idx

waypoints = "roygbv"
waypoints_len = len(waypoints)
waypoints_indices = {waypoint: index for index, waypoint in enumerate(waypoints)}
print(waypoints_indices)

total_distance = 0
prev_idx = 0 # always start at the first waypoint

waypoints_count = {waypoint: 0 for waypoint in waypoints}

with open("input.txt", "r", encoding="utf-8") as f:
    text = f.read()
    
    for char in text:
        if char == "\n":
            break
        
        waypoints_count[char] += 1

print(waypoints_count)

sorted_waypoints = [waypoints[0]] + [item for item in waypoints[1:]][::-1]

for idx, waypoint in enumerate(sorted_waypoints):
    next_idx = waypoints_indices[waypoint]
    
    # if no waypoints for that letter, skip
    if waypoints_count[waypoint] <= 0:
        continue
    
    # get the distance for first-time transitions between different letter waypoints
    # includes the transition between the initial waypoint and its next waypoint
    total_distance += get_distance(prev_idx, next_idx)
    
    print(f"prev index: {prev_idx}")
    print(f"next index: {next_idx}")
    print(f"extra distance to transition: {get_distance(prev_idx, next_idx)}")
    print(f"new total distance: {total_distance}")
    
    total_distance += waypoints_len * (waypoints_count[waypoint] - 1)
    prev_idx = next_idx
    
    print(f"current waypoint: {waypoint}")
    print(f"waypoint amount: {waypoints_count[waypoint]}")
    print(f"new total distance: {total_distance}")

print(f"final total distance: {total_distance}")