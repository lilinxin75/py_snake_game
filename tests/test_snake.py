import pytest
from game.snake import Snake
from utils.position import Position


class TestSnake:
    """Snake class tests."""

    def test_initialization(self):
        """Test snake initialization."""
        snake = Snake(Position(5, 5), initial_length=3)
        assert len(snake.body) == 3
        assert snake.head == Position(5, 5)
        assert snake.is_alive is True

    def test_initial_direction(self):
        """Test initial direction is RIGHT."""
        snake = Snake(Position(5, 5))
        assert snake.direction == 'RIGHT'

    def test_move_right(self):
        """Test moving right."""
        snake = Snake(Position(5, 5))
        snake.set_direction('RIGHT')
        snake.move(20, 10)
        assert snake.head == Position(6, 5)

    def test_move_left(self):
        """Test moving left after moving in another direction."""
        snake = Snake(Position(5, 5))
        snake.set_direction('RIGHT')
        snake.move(20, 10)
        snake.set_direction('UP')
        snake.move(20, 10)
        snake.set_direction('LEFT')
        snake.move(20, 10)
        assert snake.head == Position(5, 4)

    def test_boundary_wrap_left(self):
        """Test boundary wrap moving left from left edge."""
        snake = Snake(Position(1, 5))
        snake.set_direction('UP')
        snake.move(20, 10)
        snake.set_direction('LEFT')
        snake.move(20, 10)
        assert snake.head == Position(0, 4)

    def test_boundary_wrap_right(self):
        """Test boundary wrap moving right."""
        snake = Snake(Position(19, 5))
        snake.set_direction('RIGHT')
        snake.move(20, 10)
        assert snake.head == Position(0, 5)

    def test_boundary_wrap_up(self):
        """Test boundary wrap moving up."""
        snake = Snake(Position(5, 0))
        snake.set_direction('UP')
        snake.move(20, 10)
        assert snake.head == Position(5, 9)

    def test_boundary_wrap_down(self):
        """Test boundary wrap moving down."""
        snake = Snake(Position(5, 9))
        snake.set_direction('DOWN')
        snake.move(20, 10)
        assert snake.head == Position(5, 0)

    def test_grow(self):
        """Test snake growth."""
        snake = Snake(Position(5, 5), initial_length=3)
        initial_length = len(snake.body)
        snake.set_direction('RIGHT')
        snake.grow()
        snake.move(20, 10)
        assert len(snake.body) == initial_length + 1

    def test_grow_multiple(self):
        """Test multiple growth."""
        snake = Snake(Position(5, 5), initial_length=3)
        snake.grow(3)
        snake.set_direction('RIGHT')
        for _ in range(3):
            snake.move(20, 10)
        assert len(snake.body) == 6

    def test_reverse_direction_blocked_left(self):
        """Test that reversing to left is blocked."""
        snake = Snake(Position(5, 5))
        snake.set_direction('RIGHT')
        result = snake.set_direction('LEFT')
        assert result is False
        assert snake.direction == 'RIGHT'

    def test_reverse_direction_blocked_right(self):
        """Test that reversing to right is blocked after moving left."""
        snake = Snake(Position(5, 5))
        snake.set_direction('UP')
        snake.move(20, 10)
        snake.set_direction('LEFT')
        snake.move(20, 10)
        result = snake.set_direction('RIGHT')
        assert result is False
        assert snake.direction == 'LEFT'

    def test_reverse_direction_blocked_up(self):
        """Test that reversing to up is blocked after moving down."""
        snake = Snake(Position(5, 5))
        snake.set_direction('DOWN')
        snake.move(20, 10)
        result = snake.set_direction('UP')
        assert result is False
        assert snake.direction == 'DOWN'

    def test_reverse_direction_blocked_down(self):
        """Test that reversing to down is blocked after moving up."""
        snake = Snake(Position(5, 5))
        snake.set_direction('UP')
        snake.move(20, 10)
        result = snake.set_direction('DOWN')
        assert result is False
        assert snake.direction == 'UP'

    def test_valid_direction_change(self):
        """Test valid direction changes."""
        snake = Snake(Position(5, 5))
        assert snake.set_direction('UP') is True
        assert snake.direction == 'RIGHT'  # Direction changes on next move

    def test_self_collision_false_initially(self):
        """Test no self collision initially."""
        snake = Snake(Position(5, 5), initial_length=3)
        assert snake.check_self_collision() is False

    def test_body_set_excludes_head(self):
        """Test that body_set excludes head."""
        snake = Snake(Position(5, 5), initial_length=3)
        assert snake.head not in snake.body_set

    def test_collision_with_positions(self):
        """Test collision detection with position set."""
        snake = Snake(Position(5, 5))
        obstacles = {Position(6, 5), Position(7, 5)}
        assert snake.check_collision_with(obstacles) is False

        snake.set_direction('RIGHT')
        snake.move(20, 10)
        assert snake.check_collision_with(obstacles) is True

    def test_invalid_direction(self):
        """Test setting invalid direction."""
        snake = Snake(Position(5, 5))
        result = snake.set_direction('INVALID')
        assert result is False

    def test_snake_length(self):
        """Test __len__ method."""
        snake = Snake(Position(5, 5), initial_length=5)
        assert len(snake) == 5

    def test_head_property(self):
        """Test head property returns correct position."""
        snake = Snake(Position(10, 10))
        assert snake.head == Position(10, 10)

    def test_move_preserves_body_length(self):
        """Test that move without grow preserves body length."""
        snake = Snake(Position(5, 5), initial_length=3)
        snake.set_direction('RIGHT')
        snake.move(20, 10)
        assert len(snake.body) == 3
