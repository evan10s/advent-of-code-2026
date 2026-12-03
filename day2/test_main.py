# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "pytest>=9.2.0",
# ]
# ///


from main import get_distance
from main_part2 import get_distance as get_distance_part2


def test_basic1():
    input = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    waypoints = "roygbv"
    dist = 11

    assert get_distance(input, waypoints) == dist

def test_basic2():
    input = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    waypoints = "vbgyor"
    dist = 30

    assert get_distance(input, waypoints) == dist

def test_basic3():
    input = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    waypoints = "vvvvvv"
    dist = 35

    assert get_distance(input, waypoints) == dist

def test_basic1_part2():
    input = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    waypoints = "vrvbvg"
    dist = 33

    assert get_distance_part2(input, waypoints) == dist

def test_basic2_part2():
    input = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    waypoints = "groovyyoyo"
    dist = 55

    assert get_distance_part2(input, waypoints) == dist

def test_basic3_part2():
    input = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    waypoints = "roygbvroygbvroygbv"
    dist = 103

    assert get_distance_part2(input, waypoints) == dist

