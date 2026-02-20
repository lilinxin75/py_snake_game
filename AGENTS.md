# AGENTS.md - Project Instructions for AI Coding Agents

This document provides instructions for AI coding agents (like Claude, Cursor, Copilot) working in this repository.

## Project Overview

This is a **terminal-based Snake game** written in Python. The game runs in the command line window, featuring classic snake mechanics where the snake grows longer when eating apples.

### Game Features
- **Keyboard Control**: Move with arrow keys or WASD
- **Difficulty Scaling**: Speed increases as snake grows
- **Score System**: Track and save high scores locally
- **Boundary Wrapping**: Snake can pass through walls (wraps to opposite side)
- **Selectable Map Size**: Choose from preset map sizes before starting

### Technology Stack
- **Language**: Python 3.8+
- **Display**: Terminal/CLI (no GUI library required)
- **Input**: Keyboard input via `curses` or `keyboard` library
- **Testing**: pytest
- **Formatting**: black

### Project Structure
```
snake_game/
├── main.py              # Entry point
├── config.py            # Game configuration and constants
├── game/
│   ├── __init__.py
│   ├── engine.py        # Game loop and state management
│   ├── snake.py         # Snake entity and movement logic
│   ├── food.py          # Food/apple generation
│   └── renderer.py      # Terminal rendering
├── utils/
│   ├── __init__.py
│   ├── input_handler.py # Keyboard input handling
│   └── scoreboard.py    # Score persistence
├── tests/
│   └── test_*.py        # Unit tests
└── requirements.txt
```

## Build/Lint/Test Commands

### Running the Application
```bash
# Start the game
python main.py
```

### Testing
```bash
# Run all tests
pytest

# Run a single test file
pytest tests/test_snake.py

# Run a specific test case
pytest tests/test_snake.py::test_snake_movement -v

# Run tests with coverage
pytest --cov=. --cov-report=term-missing
```

### Formatting & Linting
```bash
# Format code with black
black .

# Format specific file
black game/snake.py

# Check formatting without changes
black --check .

# Type check (optional, if mypy is used)
mypy .
```

### Dependencies
```bash
# Install dependencies
pip install -r requirements.txt

# Install dev dependencies
pip install -r requirements-dev.txt
```

## Code Style Guidelines

### Imports
- Group imports in this order: standard library, third-party, local modules
- Use absolute imports for local modules
- Avoid wildcard imports (`from module import *`)

```python
# Standard library
import os
from typing import List, Optional, Tuple

# Third-party
import curses

# Local modules
from game.snake import Snake
from game.food import Food
from utils.input_handler import InputHandler
```

### Formatting
- Use **4 spaces** for indentation
- Maximum line length: **88 characters** (black default)
- Blank lines: 2 between top-level definitions, 1 between method definitions
- No trailing whitespace

### Naming Conventions (PEP 8)
- **Files**: `snake_case.py` (e.g., `input_handler.py`)
- **Classes**: `PascalCase` (e.g., `GameEngine`, `SnakeController`)
- **Functions/Methods**: `snake_case` (e.g., `move_snake`, `get_next_position`)
- **Constants**: `SCREAMING_SNAKE_CASE` (e.g., `MAX_SPEED`, `DEFAULT_MAP_SIZE`)
- **Private members**: Prefix with `_` (e.g., `_internal_state`)
- **Boolean variables**: Use `is_`, `has_`, `can_` prefixes (e.g., `is_alive`, `game_over`)

### Types
- Use type hints for function parameters and return types
- Use `Optional[T]` for nullable values
- Use `List[T]`, `Dict[K, V]`, `Tuple[T, ...]` for collections

```python
def move_snake(self, direction: str) -> Tuple[int, int]:
    """Move snake in the given direction."""
    ...

def get_food_position(self, snake_body: List[Tuple[int, int]]) -> Tuple[int, int]:
    """Generate random food position not overlapping with snake."""
    ...
```

### Error Handling
- Use Python built-in exceptions (no custom exception classes)
- Handle expected errors gracefully with try/except
- Provide helpful error messages

```python
try:
    key = self.screen.getch()
except curses.error:
    pass  # No input available

if not self._is_valid_direction(direction):
    raise ValueError(f"Invalid direction: {direction}")
```

### Code Organization
- One class per file
- Files should be under 300 lines
- Functions should do one thing and be under 30 lines
- Use dataclasses for simple data structures

```python
from dataclasses import dataclass

@dataclass
class Position:
    x: int
    y: int

    def __add__(self, other: 'Position') -> 'Position':
        return Position(self.x + other.x, self.y + other.y)
```

### Comments & Documentation
- Write self-documenting code; avoid obvious comments
- Use Google-style docstrings for public functions/classes
- Document complex algorithms and non-obvious decisions

```python
def calculate_next_position(self, direction: str) -> Position:
    """
    Calculate the snake's next head position.
    
    Args:
        direction: Movement direction ('UP', 'DOWN', 'LEFT', 'RIGHT')
        
    Returns:
        New position after moving one grid unit.
        Accounts for boundary wrapping.
    """
    ...
```

### Game-Specific Guidelines
- Separate game state from rendering logic
- Handle input in a dedicated module, not in game logic
- Use configurable constants for game settings (speed, map sizes)

```python
# config.py
MAP_SIZES = {
    'small': (20, 10),
    'medium': (40, 20),
    'large': (60, 30),
}

INITIAL_SPEED = 10  # frames per second
SPEED_INCREMENT = 0.5  # speed increase per food eaten
```

## Git Commit Guidelines

- Use **Conventional Commits** format: `type(scope): description`
- Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`
- Keep commits atomic and focused

Examples:
```
feat(snake): add boundary wrapping for snake movement
fix(render): correct score display position
test(food): add tests for food position generation
docs(readme): update installation instructions
```

## Important Notes

- Do NOT commit secrets, API keys, or credentials
- Run `black .` before committing
- Follow existing patterns in the codebase
- Ensure terminal rendering works correctly on different terminal sizes
- Handle keyboard interrupt (Ctrl+C) gracefully to restore terminal state
