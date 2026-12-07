import argparse
import importlib
from pathlib import Path


def main() -> None:
    # Get all the folders for the days to use for the optional arguments
    project_root = Path(__file__).resolve().parent
    day_folders = project_root.resolve().glob('day[0-9][0-9]/')
    days = [folder.name for folder in day_folders]
    days.insert(0, 'all')

    # Parse arguments- which day, which part.
    parser = argparse.ArgumentParser(
        prog='Advent of Code 2026',
        description='Manages the solutions for Advent of Code 2026 issues',
    )
    parser.add_argument(
        'day', help='Pick a specific day to run', nargs='?', default='all', choices=days
    )
    parser.add_argument(
        'part',
        help='Pick a specific part for the given day to run',
        nargs='?',
        default='both',
        choices=['both', 'pt1', 'pt2'],
    )
    parser.add_argument(
        '--example',
        help='Run with the example input, or the offical one',
        action='store_false',
        default=True,
        dest='prod',
    )
    args = parser.parse_args()

    # Import the appropriate days, run the appropriate parts
    days.pop(0)  # Remove 'all'
    if args.day == 'all':
        for day in days:
            day_module = importlib.import_module('advent_of_code_2026.' + day)
            day_module.run(args.part, args.prod)
    else:
        day_module = importlib.import_module('advent_of_code_2026.' + args.day)
        day_module.run(args.part, args.prod)
