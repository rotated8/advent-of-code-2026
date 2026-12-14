from collections import defaultdict


def pt1(grid: list) -> int:
    lights = defaultdict(set)
    for light_def in grid:
        light_id, connections = light_def.strip().split('-', maxsplit=1)
        connections = set(connections.split(','))
        lights[light_id].update(connections)
        for conn in connections:
            lights[conn].add(light_id)

    corners = set()
    edges = set()
    for l in lights:
        conns = len(lights[l])
        if conns == 2:
            corners.add(l)
        elif conns == 3:
            edges.add(l)

    size = (len(edges) // 4) + 2  # Add two for the corners
    midpoint = (size + 1) // 2  # Size is odd, add one to round up

    pointer = corners.pop()
    seen = {pointer}
    for _ in range(1, midpoint):
        conns = lights[pointer]
        next_conns = conns - seen
        seen = conns
        seen.add(pointer)
        a, b = next_conns.pop(), next_conns.pop()
        pointer = lights[a] & lights[b]
        pointer = pointer - seen
        pointer = pointer.pop()

    return pointer


def pt2(grid: list) -> int:
    # TODO
    return 0


def run(part: str = 'both', prod: bool = False) -> None:
    from pathlib import Path

    data_dir = Path(__file__).parent
    if prod:
        files = [data_dir / 'input.txt']
    else:
        files = data_dir.glob('example[0-9].txt')

    print('-------------------------')
    print('Day 05:')

    grids = []
    for file in files:
        with open(file) as infile:
            grids.append(infile.readlines())

    if part != 'pt2':
        for grid in grids:
            print(pt1(grid))
    if part != 'pt1':
        for grid in grids:
            print(pt2(grid))
