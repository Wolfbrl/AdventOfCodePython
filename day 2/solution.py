WAYPOINTS = ("r","o","y","g","b","v")
n = len(WAYPOINTS)

# reads the input string from the input file (input.txt)
def read_inputfile(file_name: str) -> str:
    reader = open(file_name) 
    input = reader.read()
    reader.close()
    return input

# helper function to calculate the distance between two points
def calculate_distance(point1: str, point2:str) -> int:
    count=0
    idx_start = WAYPOINTS.index(point1) + 1 # we start at the current index of the first point
    idx_stop = idx_start + 7 # the max distance between two points is 6, so we don't iterate more than 6 times

    for i in range(idx_start,idx_stop):
        count+=1
        idx_current = i % n # the modulus is very important, this makes it so that you go from the last index back to the first
        if WAYPOINTS[idx_current] == point2:
            return count
    return count 

# part 1
def calculate_total_distance(instructions: str) -> int:
    total_distance = 0
    starting_point = instructions[0]
    if starting_point != "r": # we always start from r
        total_distance += calculate_distance("r", instructions[0])

    for idx_point1 in range(len(instructions) -1): # now we calculate the distance between a point and the next point in the str
        idx_point2 = idx_point1 + 1
        point1 = instructions[idx_point1]
        point2 = instructions[idx_point2]

        distance = calculate_distance(point1,point2)
        total_distance += distance # add the distance between the 2 points to the total distance
    return total_distance


# part 2
def calculate_longest_distance(instructions: str) -> int:

    # put the points in order from longest distance to shortest distance (starting from "r", "r" -> "r" = 6, "r" -> "v" = 5)
    waypoints_reversed = ("r","v","b","g","y","o")

    # next, a frequency table of how much every letter is in the inputstring, already in order from highest->lowest distance
    freq_waypoints = {}
    for waypoint in waypoints_reversed:
        freq_waypoints[waypoint] = 0
    for instruction in instructions:
        freq_waypoints[instruction] += 1

    # nreorder the original inputstring into longest distance: ("y","v","v","r","r") -> ("r","r","v","v","y")
    longest_list_waypoints = []
    for wp in freq_waypoints.keys():
        longest_list_waypoints.extend(wp for i in range(freq_waypoints[wp])) # add every waypoint to the new string
    return calculate_total_distance("r"+"".join(longest_list_waypoints)) # we add an r in the beginning

    

def main() -> None:
    instructions = read_inputfile("input.txt")

    total_distance = calculate_total_distance(instructions)
    print(f"The total distance (part 1) is: {total_distance}")

    longest_distance = calculate_longest_distance(instructions)
    print(f"the longest distance (part 2) is: {longest_distance}")
    

if __name__ == "__main__":
    main()