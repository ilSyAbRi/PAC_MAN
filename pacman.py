from sys import stderr, exit, argv
from src.exceptions import ConfigError, ConfigFileError
# import src.parser as parser
import src.pyparser as parser

def main():
    try:
        if len(argv) < 2:
            print("Usage: python3 -m pacman <config_file> (e.g., config.json)", file=stderr)
            exit(1)
        json_content = parser.parser_start(argv[1])
    except ConfigError as e:
        print(e, file=stderr)
        exit(1)
if __name__ == "__main__":
    main()
