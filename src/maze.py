from mazegenerator import MazeGenerator
import random

N: int = 1
E: int = 2
S: int = 4
W: int = 8
ALL_WALLS = 15

LEFT = (0,-1)
RIGHT = (0,1)
UP = (-1,0)
DOWN = (1,0)

directions = [LEFT, RIGHT,UP, DOWN]

def gen_mazelist(config):
    maze_list = []

    for idx, level in enumerate(config.levels):
        size = (level.width, level.height)
        exit = (level.width - 1, level.height - 1)

        seed = config.seed if idx == 0 else 0

        maze = MazeGenerator(size,
                            perfect = False,
                            entry_cell = (0, 0),
                            exit_cell = exit,
                            seed = seed
                        )
        maze_list.append(maze)
    return maze_list


def get_player_spawn_pos(maze):

    if maze._height % 2 == 0:
        mid_x = maze._height // 2 -1
    else:
        mid_x = maze._height // 2

    if maze._width % 2 == 0:
        mid_y = maze._width // 2 -1
    else:
        mid_y = maze._width // 2

    middle_pos = (mid_x, mid_y)

    while maze.maze[middle_pos[0]][middle_pos[1]] == 15:
        for d in directions:
            mid_x = middle_pos[0] + d[0]
            mid_y = middle_pos[1] + d[1]
            if maze._maze[mid_x][mid_y] != 15:
                middle_pos = (mid_x, mid_y)
                break

    for x, row in enumerate(maze.maze):
        for y, col in enumerate(row):
            if (x,y) == middle_pos:
                print(f"P  |", end ='')
            elif maze._maze[x][y] == 15:
                print(f"███|", end ='')
            else:
                print(f"{col:3}|", end ='')
        print()
    return middle_pos

def get_super_pacgums_pos(maze):

    last_column = maze._width - 1
    last_row = maze._height - 1

    spawn_pts = {
        "top_left": (0, 0),
        "top_right": (0, last_column),
        "bot_left": (last_row, 0),
        "bot_right": (last_row, last_column)
    }

    return spawn_pts

def get_ghost_spawn_pos(maze):

    last_column = maze._width - 1
    last_row = maze._height - 1

    potential_pos = {
        "top_left": [(0,1), (1,0)],
        "top_right": [(0, last_column - 1), (1, last_column)],
        "bot_left": [(last_row - 1, 0),(last_row, 1)],
        "bot_right": [
            (last_row, last_column - 1), (last_row - 1, last_column)]
    }

    for location, options in potential_pos.items():
        for option in options:
            x,y = option
            if maze.maze[x][y] != ALL_WALLS:
                potential_pos[location] = option
                break
    return potential_pos

def get_excluded_pos(maze, player_spawn_pos, super_pacgums_pos):
    excluded = set()
    for x, row in enumerate(maze.maze):
        for y, col in enumerate(row):
            if maze.maze[x][y] == ALL_WALLS:
                excluded.add((x,y))
    excluded.add(player_spawn_pos)
    excluded.update(super_pacgums_pos.values())

    return excluded


def get_pacgums_pos(maze, pacgum_count, excluded):
    available_spots = set()
    for x, row in enumerate(maze.maze):
        for y, col in enumerate(row):
            if (x,y) not in excluded:
                available_spots.add((x,y))

    n_spots = len(available_spots)
    if pacgum_count >= n_spots:
        return available_spots
    else:
        sparse_pacgums = set()
        place_rate = (pacgum_count / n_spots) * 100
        while len(sparse_pacgums) < pacgum_count:
            for spot in available_spots:
                if len(sparse_pacgums) == pacgum_count:
                    break
                is_success = random.randint(0, 100) < place_rate
                if is_success:
                    sparse_pacgums.add(spot)

        return (sparse_pacgums)
