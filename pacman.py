from sys import stderr, exit, argv
from src.parser import Config
import src.maze as maze
from src.maze import Maze

def main() -> None:

    try:
        if len(argv) < 2:
            print("Usage: python3 -m pacman <config_file>"
                  " (e.g., config.json)", file=stderr)
            exit(1)
        config = Config.parse_file(argv[1])
        mazes = Maze.gen_mazelist(config)
        player_spawn_pos = Maze.get_player_spawn_pos(
            mazes[3])
        super_pacgums_pos = Maze.get_super_pacgums_pos(mazes[3])
        ghost_spawn_pos = Maze.get_ghost_spawn_pos(mazes[3])
        excluded = Maze.get_excluded_pos(
            mazes[3], player_spawn_pos, super_pacgums_pos)
        pacgums_pos = Maze.get_pacgums_pos(
            mazes[3],config.pacgum_count, excluded)

        for x, row in enumerate(mazes[3].maze):
            for y, col in enumerate(row):
                if mazes[3].maze[x][y] == 15:
                    print(f"███|", end ='')
                elif (x,y) == player_spawn_pos:
                    print("P  |", end ='')
                elif (x,y) in super_pacgums_pos.values():
                    print("SP |", end ='')
                elif (x,y) in ghost_spawn_pos.values():
                    print("GH |", end ='')
                elif (x,y) in pacgums_pos:
                    print("PAC|", end ='')
                else:
                    print(f"{col:3}|", end ='')
            print()


#remove this
    except ValueError as e:
        print(e, file=stderr)
        exit(1)


if __name__ == "__main__":
    main()
