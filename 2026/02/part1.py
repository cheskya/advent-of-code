# part 1
# input.txt describes the program of the robot

waypoints = "roygbv"
waypoints_len = len(waypoints)
waypoints_dict = {waypoint: index for index, waypoint in enumerate(waypoints)}
print(waypoints_dict)

total_distance = 0
prev_idx = 0 # always start at the first waypoint

with open("input.txt", "r", encoding="utf-8") as f:
    text = f.read()
    
    for char in text:
        if char == "\n":
            break
        
        next_idx = waypoints_dict[char]
        
        print(f"prev waypoint idx: {prev_idx}")
        print(f"next waypoint idx: {next_idx}")
        
        if next_idx > prev_idx:
            total_distance += next_idx - prev_idx
        elif next_idx <= prev_idx:
            total_distance += (waypoints_len - prev_idx) + next_idx
        
        prev_idx = next_idx
        
        print(f"total distance: {total_distance}")

print(f"final total distance: {total_distance}")