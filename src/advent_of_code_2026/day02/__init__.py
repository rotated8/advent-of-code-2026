from pathlib import Path

WAYPOINTS = 'roygbvroygbv'


def parse_input(prod: bool = False) -> list:
    infile = Path(__file__).parent
    if prod:
        infile = infile / 'input.txt'
    else:
        infile = infile / 'example.txt'

    with open(infile) as prog_file:
        return prog_file.readlines()


def pt1(program: str) -> int:
    distance = 0
    position = 1

    for next_waypoint in program.strip():
        dist = WAYPOINTS.index(next_waypoint, position) - position + 1
        distance += dist
        position += dist
        if position >= 6:
            position -= 6

    return distance


def pt2(program: list) -> int:
    counts = {ch: program.count(ch) for ch in 'roygbv' if program.count(ch) > 0}
    waypoint = 'r'
    rearranged_program = ''

    for _ in range(len(counts)):
        waypoint = find_next_waypoint(waypoint, counts.keys())
        rearranged_program += waypoint * counts[waypoint]
        del counts[waypoint]

    return pt1(rearranged_program)


def find_next_waypoint(current: str, options: list) -> str:
    start = WAYPOINTS.index(current) + 1  # Move past the current index. Useful for first selection.
    position = 0

    for option in options:
        distance = WAYPOINTS.index(option, start)
        position = max(position, distance)

    return WAYPOINTS[position]


def run(part: str, prod: bool = False) -> None:
    print('-------------------------')
    print('Day 02:')
    programs = parse_input(prod)
    if part != 'pt2':
        for program in programs:
            print(pt1(program))
    if part != 'pt1':
        for program in programs:
            print(pt2(program))
