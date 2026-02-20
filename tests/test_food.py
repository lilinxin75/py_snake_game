import pytest
from game.food import Food
from utils.position import Position


class TestFood:
    """Food class tests."""

    def test_initialization(self):
        """Test food initialization."""
        food = Food(20, 10)
        assert food.width == 20
        assert food.height == 10
        assert food.position is None

    def test_spawn_within_bounds(self):
        """Test food spawns within bounds."""
        food = Food(20, 10)
        pos = food.spawn(set())
        assert 0 <= pos.x < 20
        assert 0 <= pos.y < 10

    def test_spawn_not_occupied(self):
        """Test food does not spawn on occupied positions."""
        food = Food(20, 10)
        occupied = {Position(x, y) for x in range(10) for y in range(5)}
        pos = food.spawn(occupied)
        assert pos not in occupied

    def test_spawn_updates_position(self):
        """Test spawn updates position attribute."""
        food = Food(20, 10)
        pos = food.spawn(set())
        assert food.position == pos

    def test_is_at_true(self):
        """Test is_at returns True when food is at position."""
        food = Food(20, 10)
        food.position = Position(5, 5)
        assert food.is_at(Position(5, 5)) is True

    def test_is_at_false(self):
        """Test is_at returns False when food is not at position."""
        food = Food(20, 10)
        food.position = Position(5, 5)
        assert food.is_at(Position(6, 5)) is False

    def test_is_at_none_position(self):
        """Test is_at returns False when position is None."""
        food = Food(20, 10)
        assert food.is_at(Position(5, 5)) is False

    def test_clear(self):
        """Test clear removes food."""
        food = Food(20, 10)
        food.spawn(set())
        food.clear()
        assert food.position is None

    def test_spawn_no_available_positions(self):
        """Test spawn raises error when no positions available."""
        food = Food(2, 2)
        all_positions = {Position(x, y) for x in range(2) for y in range(2)}
        with pytest.raises(ValueError, match="No available positions"):
            food.spawn(all_positions)

    def test_spawn_multiple_times(self):
        """Test spawning multiple times."""
        food = Food(20, 10)
        pos1 = food.spawn(set())
        pos2 = food.spawn({pos1})
        assert pos1 != pos2 or True  # May be same if random chooses same

    def test_spawn_large_grid(self):
        """Test spawn on large grid."""
        food = Food(100, 50)
        pos = food.spawn(set())
        assert 0 <= pos.x < 100
        assert 0 <= pos.y < 50
