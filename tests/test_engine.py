import pytest
from game.engine import GameEngine, GameState


class TestGameEngine:
    """GameEngine class tests."""

    def test_initial_state(self):
        """Test initial state is MENU."""
        engine = GameEngine('medium')
        assert engine.state == GameState.MENU

    def test_map_size_small(self):
        """Test small map size."""
        engine = GameEngine('small')
        assert engine.width == 20
        assert engine.height == 10

    def test_map_size_medium(self):
        """Test medium map size."""
        engine = GameEngine('medium')
        assert engine.width == 40
        assert engine.height == 20

    def test_map_size_large(self):
        """Test large map size."""
        engine = GameEngine('large')
        assert engine.width == 60
        assert engine.height == 30

    def test_default_map_size(self):
        """Test default map size."""
        engine = GameEngine()
        assert engine.width == 40
        assert engine.height == 20

    def test_invalid_map_size_uses_default(self):
        """Test invalid map size uses default."""
        engine = GameEngine('invalid')
        assert engine.width == 40
        assert engine.height == 20

    def test_start_creates_snake(self):
        """Test start creates snake."""
        engine = GameEngine('small')
        engine.start()
        assert engine.snake is not None

    def test_start_creates_food(self):
        """Test start creates food."""
        engine = GameEngine('small')
        engine.start()
        assert engine.food is not None

    def test_start_resets_score(self):
        """Test start resets score."""
        engine = GameEngine('small')
        engine.start()
        assert engine.score == 0

    def test_start_sets_playing_state(self):
        """Test start sets PLAYING state."""
        engine = GameEngine('small')
        engine.start()
        assert engine.state == GameState.PLAYING

    def test_is_running_true_when_playing(self):
        """Test is_running returns True when playing."""
        engine = GameEngine('small')
        engine.start()
        assert engine.is_running is True

    def test_is_running_false_in_menu(self):
        """Test is_running returns False in menu."""
        engine = GameEngine('small')
        assert engine.is_running is False

    def test_is_game_over_false_when_playing(self):
        """Test is_game_over returns False when playing."""
        engine = GameEngine('small')
        engine.start()
        assert engine.is_game_over is False

    def test_update_returns_false_when_not_playing(self):
        """Test update returns False when not playing."""
        engine = GameEngine('small')
        assert engine.update() is False

    def test_update_returns_true_when_playing(self):
        """Test update returns True when playing."""
        engine = GameEngine('small')
        engine.start()
        assert engine.update() is True

    def test_handle_direction_input(self):
        """Test direction input handling."""
        engine = GameEngine('small')
        engine.start()
        result = engine.handle_direction_input('UP')
        assert result is True

    def test_handle_direction_input_when_not_playing(self):
        """Test direction input ignored when not playing."""
        engine = GameEngine('small')
        result = engine.handle_direction_input('UP')
        assert result is False

    def test_handle_invalid_direction(self):
        """Test invalid direction input."""
        engine = GameEngine('small')
        engine.start()
        result = engine.handle_direction_input('INVALID')
        assert result is False

    def test_pause_toggles_state(self):
        """Test pause toggles state."""
        engine = GameEngine('small')
        engine.start()
        engine.pause()
        assert engine.state == GameState.PAUSED
        engine.pause()
        assert engine.state == GameState.PLAYING

    def test_resume_from_pause(self):
        """Test resume from pause."""
        engine = GameEngine('small')
        engine.start()
        engine.pause()
        engine.resume()
        assert engine.state == GameState.PLAYING

    def test_initial_speed(self):
        """Test initial speed based on difficulty."""
        from config import DIFFICULTIES
        engine = GameEngine('small', 'easy')
        engine.start()
        assert engine.speed == DIFFICULTIES['easy']['speed']

    def test_difficulty_settings(self):
        """Test different difficulty settings."""
        from config import DIFFICULTIES
        for diff_key, diff_data in DIFFICULTIES.items():
            engine = GameEngine('small', diff_key)
            assert engine.speed == diff_data['speed']
            assert engine.difficulty_key == diff_key

    def test_get_delay_ms(self):
        """Test delay calculation."""
        engine = GameEngine('small')
        engine.start()
        delay = engine.get_delay_ms()
        assert delay > 0

    def test_update_moves_snake(self):
        """Test update moves snake."""
        engine = GameEngine('small')
        engine.start()
        initial_head = engine.snake.head
        engine.update()
        assert engine.snake.head != initial_head

    def test_update_increases_score_on_food(self):
        """Test score increases when eating food."""
        from game.snake import Snake
        from game.food import Food
        from utils.position import Position
        engine = GameEngine('small')
        engine.start()
        # Get food position and move snake toward it
        food_pos = engine.food.position
        snake = engine.snake
        # Force food to be in front of snake
        engine.food.spawn({snake.head})
        # Set food right next to head
        dx, dy = {'RIGHT': (1, 0), 'LEFT': (-1, 0), 'UP': (0, -1), 'DOWN': (0, 1)}[snake.direction]
        new_food_pos = Position(snake.head.x + dx, snake.head.y + dy)
        new_food_pos = new_food_pos.wrap(engine.width, engine.height)
        engine.food.position = new_food_pos
        engine.update()
        assert engine.score == 1
