from enum import IntEnum
from itertools import combinations
import json
import emoji


class Sphere(IntEnum):
    PURPLE = 5
    BLUE = 10
    TEAL = 20
    GREEN = 35
    YELLOW = 55
    ORANGE = 90


def generate_oq(positions = str, include_red = True):
    positions = decompress_positions(positions)
    grid = {}
    for y in [1, 2, 3, 4, 5]:
        for x in [1, 2, 3, 4, 5]:
            if (x, y) in positions:
                grid[(y, x)] = Sphere.PURPLE.value
                continue
            score = 0
            for pos in positions:
                if is_adjacent((x, y), pos):
                    score += 1
            match(score):
                case 0:
                    grid[(y, x)] = Sphere.BLUE.value
                case 1:
                    grid[(y, x)] = Sphere.TEAL.value
                case 2:
                    grid[(y, x)] = Sphere.GREEN.value
                case 3:
                    grid[(y, x)] = Sphere.YELLOW.value
                case 4:
                    grid[(y, x)] = Sphere.ORANGE.value
    return grid
            
            
def is_adjacent(pos1: tuple, pos2: tuple):
    return abs(pos1[0] - pos2[0]) <= 1 and abs(pos1[1] - pos2[1]) <= 1


def print_oq(oq: dict, console = True):
    for y in [1, 2, 3, 4, 5]:
        for x in [1, 2, 3, 4, 5]:
            match oq[(y, x)]:
                case Sphere.BLUE:
                    print(emoji.emojize(':blue_heart:'), end=' ')
                case Sphere.TEAL:
                    print(emoji.emojize(':light_blue_heart:').strip(), end=f"{'  ' if console else ' '}")
                case Sphere.GREEN:
                    print(emoji.emojize(':green_heart:').strip(), end=' ')
                case Sphere.YELLOW:
                    print(emoji.emojize(':yellow_heart:').strip(), end=' ')
                case Sphere.ORANGE:
                    print(emoji.emojize(':orange_heart:').strip(), end=' ')
                case Sphere.PURPLE:
                    print(emoji.emojize(':purple_heart:').strip(), end=' ')
                case Sphere.RED:
                    print(emoji.emojize(':red_heart:').strip(), end=f"{'  ' if console else ' '}")
        print()
        
        
def get_max(oq: dict):
    values = sorted(oq.values(), reverse=True)
    return sum(values[0:6])


def compress_positions(positions: list[tuple]):
    return ''.join([f"{x}{y}" for x, y in positions])


def decompress_positions(positions: str):
    return [(int(positions[i]), int(positions[i + 1])) for i in range(0, len(positions), 2)]


def generate_positions():
    GRID_POSITIONS = [(x, y) for y in range(1, 6) for x in range(1, 6)]
    return [compress_positions(positions) for positions in combinations(GRID_POSITIONS, 4)]


def compile_all_oqs(filename = 'oq.json'):
    results = {}
    for positions in generate_positions():
        oq = generate_oq(positions)
        score = get_max(oq)
        if score not in results:
            results[score] = []
        results[score].append(positions)
        
    results_sorted = {k: v for k, v in sorted(results.items(), key=lambda item: item[0], reverse=True)}
    with open(filename, 'w') as f:
        f.write(json.dumps(results_sorted, indent=4))


def get_all_oqs(filename = 'oq.json'):
    with open(filename, 'r') as f:
        return json.load(f)
