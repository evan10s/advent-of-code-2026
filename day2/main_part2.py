from collections import defaultdict
from dataclasses import dataclass

@dataclass
class BestPossibleDist:
    extended_input: str
    waypoint: str
    dist: int

def _get_possible_dists(input: str, current_position: int, available_waypoints: str):
    possibilities: dict[str, int] = dict()
    for waypoint in available_waypoints:
        waypoint_idx = input.find(waypoint, current_position + 1)
        print("Waypoint idx in input =", waypoint_idx)
        if waypoint_idx == -1:
            input *= 2
            waypoint_idx = input.find(waypoint, current_position + 1)
        dist = waypoint_idx - current_position
        possibilities[waypoint] = dist

    best_waypoint = list(possibilities.items())[0][0]
    best_distance = list(possibilities.items())[0][1]
    for waypoint, dist in possibilities.items():
        if dist > best_distance:
            best_distance = dist
            best_waypoint = waypoint

    return BestPossibleDist(
        extended_input=input, waypoint=best_waypoint, dist=best_distance
    )

def get_distance(input: str, waypoints: str) -> int:
    current_position = 0
    total_dist = 0

    print("Input:", input)
    print("Program:", waypoints)

    for waypoint in waypoints:
        best = _get_possible_dists(input, current_position, waypoints)
        input = best.extended_input
        waypoints = waypoints.replace(best.waypoint, "", 1)

        total_dist += best.dist
        current_position += best.dist
        print("Current position now", current_position)

        print("Total distance now", total_dist)

    return total_dist

if __name__ == "__main__":
    with open("input.txt") as f:
        line = f.readline()
        get_distance("roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv", line)