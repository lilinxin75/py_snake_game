# 🐍 Terminal Snake Game

A classic Snake game running in the terminal, written in Python using curses.

## Features

- Terminal-based rendering (no GUI library required)
- Keyboard controls: Arrow keys or WASD
- Boundary wrapping (snake passes through walls)
- Increasing difficulty (speed increases as snake grows)
- Local high score persistence
- Selectable map sizes (small/medium/large)

## Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/snake_game.git
cd snake_game

# Install dependencies
pip install -r requirements.txt

# Install dev dependencies (optional, for testing)
pip install -r requirements-dev.txt
```

## Usage

```bash
python main.py
```

## Controls

| Key | Action |
|-----|--------|
| ↑ / W | Move Up |
| ↓ / S | Move Down |
| ← / A | Move Left |
| → / D | Move Right |
| P | Pause/Resume |
| Q | Quit |

## Map Sizes

- **Small**: 20x10
- **Medium**: 40x20 (default)
- **Large**: 60x30

Select map size from the menu before starting.

## Testing

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=. --cov-report=term-missing
```

## Requirements

- Python 3.8+
- Terminal with curses support (pre-installed on Linux/macOS)
- For Windows: `pip install windows-curses`

## Project Structure

```
snake_game/
├── main.py              # Entry point
├── config.py            # Game configuration
├── game/
│   ├── engine.py        # Game loop and state
│   ├── snake.py         # Snake entity
│   ├── food.py          # Food generation
│   └── renderer.py      # Terminal rendering
├── utils/
│   ├── position.py      # Position class
│   ├── input_handler.py # Keyboard input
│   └── scoreboard.py    # High score management
└── tests/               # Unit tests
```

## License

MIT License - see LICENSE file for details.

## Author

Your Name