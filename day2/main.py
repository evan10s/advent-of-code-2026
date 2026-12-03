def get_distance(input: str, waypoints: str) -> int:
    current_position = 0
    total_dist = 0

    # if len(waypoints) > len(input):
    #     input = input * (len(waypoints) // len(input) + 100)
    #     print("Extended input:", input)

    print("Input:", input)
    for waypoint in waypoints:
        # print("================")
        # print("Waypoint:", waypoint)
        waypoint_idx = input.find(waypoint, current_position + 1)
        # print("Waypoint idx in input =", waypoint_idx)
        if waypoint_idx == -1:
            input *= 2
            print("Extended input:", input)
            waypoint_idx = input.find(waypoint, current_position + 1)

        total_dist += waypoint_idx - current_position
        current_position = waypoint_idx
        # print("Current position now", current_position)

        print("Total distance now", total_dist)

    return total_dist

if __name__ == "__main__":
    with open("input.txt") as f:
        line = f.readline()
        get_distance("roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv", line)