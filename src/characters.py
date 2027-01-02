from src.maze import Maze, Direction, STOP
from src.parser import Config
import random
GHOSTS = {
    "Blinky": "red",
    "Pinky": "pink",
    "Inky": "cyan",
    "Clyde": "orange"
}

class Character:
    def __init__(self, spawn_pos):
        self.spawn_pos = spawn_pos
        self.current_pos = spawn_pos
        self.direction: Direction = STOP

    def move(self, maze:Maze, dir):
        if maze.can_move(self.current_pos, dir):
            self.direction = dir
            x, y = self.current_pos
            dx, dy = dir
            self.current_pos = (x + dx, y + dy)
            return True
        else:
            return False

    def respawn(self):
        self.current_pos = self.spawn_pos
        self.direction = STOP

class Player(Character):
    pass

class Ghost(Character):
    def __init__(self, spawn_pos, name, color):
        super().__init__(spawn_pos)
        self.name = name
        self.color= color
        self.edible = False
        self.respawn_timer = 0.0
