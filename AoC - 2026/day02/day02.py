def to_char_array(input_string: str) -> list[str]:
    return list(input_string.strip())

def calculate_distance(index, prior_index, sequence_length):
    distance = index - prior_index
    if distance <= 0:
        distance += sequence_length
    return distance

repeated_sequence = to_char_array("roygbv")

#Read input from a file and convert it to a character array.
with open("input.txt", "r") as input_file:
    line = input_file.readline()
route = to_char_array(line)
route_counts = {char: 0 for char in repeated_sequence}
for char in route:
    route_counts[char] += 1
print(f"Route counts: {route_counts}")
sequence_length = len(repeated_sequence)
distance = 0
total_distance = 0
last_char_index = 0
for char in route:
    index = repeated_sequence.index(char)
    distance = calculate_distance(index, last_char_index, sequence_length)
    total_distance += distance
    last_char_index = index

#Add 1 for each step taken by the robot, except for the first step.
print(f"Total distance traveled by the robot (default): {total_distance}")

longest_path_sequence = to_char_array("rvbgyo")
last_index = 0
new_sequence = []
total_distance = 0
for char in longest_path_sequence:
    if route_counts[char] == 0:
        continue
    while route_counts[char] > 0:
        new_sequence.append(char)
        route_counts[char] -= 1
        index = repeated_sequence.index(char)
        distance = calculate_distance(index, last_index, sequence_length)
        total_distance += distance
        last_index = index
print(f"Total distance traveled by the robot (longest): {total_distance}")


