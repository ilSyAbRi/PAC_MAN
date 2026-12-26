from time import sleep

from mazegenerator import MazeGenerator

N: int = 1
E: int = 2
S: int = 4
W: int = 8
ALL_WALLS = 15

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
    # print(maze._width)
    # print(maze._height)


    if maze._width % 2 == 0:

        mid_x = maze._height // 2 -1
    else:
        mid_x = maze._height // 2

    if maze._width % 2 == 0:
        mid_y = maze._width // 2 -1
    else:
        mid_y = maze._width // 2

    middle_pos = (mid_x, mid_y)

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
    top_left = 0, 0
    top_right  = 0, maze._width -1
    bot_left = maze._height -1, 0
    bot_right = maze._height -1, maze._width -1

    spawn_points = [top_left, top_right, bot_left, bot_right]

    # for x, row in enumerate(maze.maze):
    #         for y, col in enumerate(row):
    #             print(col, end='')
    #         print()

    return spawn_points

def get_ghost_spawn_pos(maze):
     top_left = [(0,1), (1,0)]
     top_right  = [0, maze._width -2], [1, maze._width -1]
     bot_left
