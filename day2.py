waypoints = "roygbvROYGBV"
distances = {}
index = 1
for waypoint in waypoints:
    distances[waypoint] = index
    index += 1

print(distances)

with open("day2_input.txt") as infile:
    for line in infile: # there is only one line

        distance_traveled = 0
        current_location = "r".lower()

        for waypoint in line.strip():
            new_distance_short = distances[waypoint] - distances[current_location]
            new_distance_long = distances[waypoint.upper()] - distances[current_location]
            
            if new_distance_short < 1:
                distance_traveled += new_distance_long
            else:
                distance_traveled += new_distance_short
              
            current_location = waypoint

        # Part 1 answer
        print(distance_traveled)

# Part 2
with open("day2_input.txt") as infile:
    for line in infile:
        waypoints = list(line)
        current_location = "r"
        distance_traveled = 0

        while len(waypoints) > 0:
            max_location = ""
            max_distance = 0
            
            for waypoint in waypoints:
                new_distance_short = distances[waypoint] - distances[current_location]
                new_distance_long = distances[waypoint.upper()] - distances[current_location]
                if new_distance_short > 0:
                    if new_distance_short > max_distance:
                        max_location, max_distance = waypoint, new_distance_short
                        print(f"max distance found: from {current_location} to {max_location} is {max_distance}")
                else:
                    if new_distance_long > max_distance:
                        max_location, max_distance = waypoint, new_distance_long
                        print(f"max distance found: from {current_location} to {max_location} is {max_distance}")

                    
            print(f"SAVED! from {current_location} to {max_location} is the furthest!")
            distance_traveled += max_distance
            waypoints.remove(max_location)
            current_location = max_location

        print(distance_traveled)

with open("day2_input.txt") as infile:
    for line in infile:
        waypoints = list(line)
        unique_waypoints_count = len(set(waypoints))
        distance_traveled = unique_waypoints_count * len(waypoints) - unique_waypoints_count
        print(f"{unique_waypoints_count} unique waypoints, {len(waypoints)} total waypoints, {distance_traveled} distance traveled")