from sys import stderr, exit
from src.exceptions import ConfigError
import src.parser as parser

def main():
    try:
        json_content = parser.parser_start("config.json")
    except ConfigError as e:
        print(e, file=stderr)
        exit()
if __name__ == "__main__":
    main()
