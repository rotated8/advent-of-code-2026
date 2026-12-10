from pathlib import Path


def parse_input(prod: bool = False) -> list:
    data_dir = Path(__file__).parent
    if prod:
        files = [data_dir / 'input.txt']
    else:
        files = data_dir.glob('example[0-9].txt')

    maps = []
    for infile in files:
        with open(infile) as forest_map:
            maps.append([line.strip() for line in forest_map])

    return maps


def pt1(forest: list) -> int:
    count = 0
    horiz_extent = len(forest[0])
    vert_extent = len(forest)

    for vert_idx, row in enumerate(forest):
        for horiz_idx, space in enumerate(row):
            if space == '#':
                max_size = min(horiz_extent - horiz_idx, vert_extent - vert_idx)
                for size in range(1, max_size):
                    if row[horiz_idx + size] == '.':
                        continue
                    if forest[vert_idx + size][horiz_idx] == '.':
                        continue
                    if forest[vert_idx + size][horiz_idx + size] == '.':
                        continue
                    count += 1

    return count


def pt2(forest: list) -> int:
    count = 0
    horiz_extent = len(forest[0])
    vert_extent = len(forest)

    for vert_idx, row in enumerate(forest):
        for horiz_idx, space in enumerate(row):
            max_size = min(horiz_extent - horiz_idx, vert_extent - vert_idx)
            for size in range(1, max_size):
                # Size was the size of the square being checked.
                # Now, it's the size of the bounding box our rotated square may lie on.
                # Get the sides of that box
                top = row[horiz_idx : horiz_idx + size]
                right = [forest_row[horiz_idx + size] for forest_row in forest[vert_idx : vert_idx + size]]
                # The bottom and left sides are reversed so the idx math is simple
                bottom = forest[vert_idx + size][horiz_idx + size : horiz_idx : -1]
                left = [forest_row[horiz_idx] for forest_row in forest[vert_idx + size : vert_idx : -1]]
                sides = (top, right, bottom, left)

                # Check the indices around the edge of the box.
                for idx in range(size):
                    at_sites = {side[idx] for side in sides}
                    if len(at_sites) == 1 and '#' in at_sites:
                        count += 1

    return count


def run(part: str, prod: bool = False) -> None:
    print('-------------------------')
    print('Day 03:')
    forests = parse_input(prod)
    if part != 'pt2':
        for forest in forests:
            print(pt1(forest))
    if part != 'pt1':
        for forest in forests:
            print(pt2(forest))
