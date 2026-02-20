from enum import Enum
from typing import Optional, Set
from game.snake import Snake
from game.food import Food
from utils.position import Position
from config import (
    MAP_SIZES,
    DEFAULT_MAP_SIZE,
    DIFFICULTIES,
    DEFAULT_DIFFICULTY,
    DIRECTIONS,
    INITIAL_SNAKE_LENGTH,
)


class GameState(Enum):
    """Game state enumeration."""
    MENU = 'menu'
    DIFFICULTY_MENU = 'difficulty_menu'
    PLAYING = 'playing'
    PAUSED = 'paused'
    GAME_OVER = 'game_over'


class GameEngine:
    """
    Game engine managing game loop and state.
    
    Attributes:
        width: Grid width
        height: Grid height
        snake: Snake instance
        food: Food instance
        score: Current score
        state: Current game state
        speed: Current frame rate (FPS)
    """

    def __init__(self, map_size_key: str = DEFAULT_MAP_SIZE, difficulty_key: str = DEFAULT_DIFFICULTY):
        """
        Initialize game engine.
        
        Args:
            map_size_key: Map size key ('small', 'medium', 'large')
            difficulty_key: Difficulty key ('easy', 'normal', 'hard', 'nightmare')
        """
        size = MAP_SIZES.get(map_size_key, MAP_SIZES[DEFAULT_MAP_SIZE])
        self.width = size[0]
        self.height = size[1]
        self.map_size_key = map_size_key

        difficulty = DIFFICULTIES.get(difficulty_key, DIFFICULTIES[DEFAULT_DIFFICULTY])
        self.speed = difficulty['speed']
        self.difficulty_key = difficulty_key

        self.snake: Optional[Snake] = None
        self.food: Optional[Food] = None
        self.score = 0
        self.high_score = 0
        self.state = GameState.MENU

    @property
    def is_running(self) -> bool:
        """Check if game is running."""
        return self.state == GameState.PLAYING

    @property
    def is_game_over(self) -> bool:
        """Check if game is over."""
        return self.state == GameState.GAME_OVER

    def start(self) -> None:
        """Start a new game."""
        center_x = self.width // 2
        center_y = self.height // 2

        self.snake = Snake(
            Position(center_x, center_y),
            initial_length=INITIAL_SNAKE_LENGTH
        )
        self.food = Food(self.width, self.height)
        self.food.spawn(self.snake.body_set | {self.snake.head})
        self.score = 0
        self.state = GameState.PLAYING

    def update(self) -> bool:
        """
        Update game state for one frame.
        
        Returns:
            True if game should continue
        """
        if self.state != GameState.PLAYING:
            return False

        assert self.snake is not None and self.food is not None

        self.snake.move(self.width, self.height)

        if self._check_food_collision():
            self.snake.grow()
            self.score += 1
            self.food.spawn(self.snake.body_set | {self.snake.head})

        if self.snake.check_self_collision():
            self.state = GameState.GAME_OVER
            return False

        return True

    def handle_direction_input(self, direction: str) -> bool:
        """
        Handle direction input.
        
        Args:
            direction: Direction string ('UP', 'DOWN', 'LEFT', 'RIGHT')
            
        Returns:
            True if input was handled
        """
        if self.state == GameState.PLAYING and direction in DIRECTIONS:
            if self.snake is not None:
                return self.snake.set_direction(direction)
        return False

    def pause(self) -> None:
        """Toggle pause state."""
        if self.state == GameState.PLAYING:
            self.state = GameState.PAUSED
        elif self.state == GameState.PAUSED:
            self.state = GameState.PLAYING

    def resume(self) -> None:
        """Resume from pause."""
        if self.state == GameState.PAUSED:
            self.state = GameState.PLAYING

    def _check_food_collision(self) -> bool:
        """Check if snake ate food."""
        if self.food is None or self.snake is None:
            return False
        return self.food.is_at(self.snake.head)

    def get_delay_ms(self) -> int:
        """Get frame delay in milliseconds."""
        return int(1000 / self.speed)
