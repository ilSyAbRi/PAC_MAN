from sys import stderr, exit, argv
from src.parser import Config
import src.maze as maze
from src.maze import Maze
from src.game import Game

def main() -> None:
    try:
        if len(argv) < 2:
            print("Usage: python3 -m pacman <config_file>"
                  " (e.g., config.json)", file=stderr)
            exit(1)
        config = Config.parse_file(argv[1])
        game = Game(config)
        if game.load_level(5) and game.level is not None:
            game.level.debug_print()

    except Exception as e:
        print(e, file=stderr)
        exit(1)


if __name__ == "__main__":
    main()
