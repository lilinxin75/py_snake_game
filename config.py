"""
Snake Game Configuration

This module contains all game configuration constants and settings.
"""

# Map size options (width, height) in characters
MAP_SIZES = {
    'small': (20, 10),
    'medium': (40, 20),
    'large': (60, 30),
}
DEFAULT_MAP_SIZE = 'medium'

# Difficulty settings (speed in frames per second)
DIFFICULTIES = {
    'easy': {'speed': 5, 'label': '简单'},
    'normal': {'speed': 8, 'label': '普通'},
    'hard': {'speed': 12, 'label': '困难'},
    'nightmare': {'speed': 18, 'label': '噩梦'},
}
DEFAULT_DIFFICULTY = 'normal'

# Game symbols for terminal display
SNAKE_HEAD = '@'
SNAKE_BODY = 'o'
FOOD = '*'
WALL = '#'
EMPTY = ' '

# Direction vectors (dx, dy)
DIRECTIONS = {
    'UP': (0, -1),
    'DOWN': (0, 1),
    'LEFT': (-1, 0),
    'RIGHT': (1, 0),
}

# Score file path
SCORE_FILE = 'data/highscores.json'

# Initial snake length
INITIAL_SNAKE_LENGTH = 3
