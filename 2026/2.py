def calculate_distance(program):
    colors = "roygbv"

    current = 0
    total_distance = 0

    for instruction in program:
        target = colors.index(instruction)

        distance = (target - current) % 6

        if distance == 0:
            distance = 6

        total_distance += distance
        current = target

    return total_distance

from collections import Counter

def calculate_max_distance(program):
    colors = "roygbv"
    counts = Counter(program)

    current = 0
    total_distance = 0

    for _ in range(len(program)):

        for distance in range(6, 0, -1):

            target = (current + distance) % 6
            color = colors[target]

            if counts[color] > 0:
                counts[color] -= 1
                current = target
                total_distance += distance
                break

    return total_distance


sample_input = input()
print(calculate_distance(sample_input))
print(calculate_max_distance(sample_input))