import pytest
from utils.position import Position


class TestPosition:
    """Position class tests."""

    def test_initialization(self):
        """Test position initialization."""
        pos = Position(5, 10)
        assert pos.x == 5
        assert pos.y == 10

    def test_addition(self):
        """Test position addition."""
        pos1 = Position(3, 4)
        pos2 = Position(1, 2)
        result = pos1 + pos2
        assert result.x == 4
        assert result.y == 6

    def test_subtraction(self):
        """Test position subtraction."""
        pos1 = Position(5, 7)
        pos2 = Position(2, 3)
        result = pos1 - pos2
        assert result.x == 3
        assert result.y == 4

    def test_to_tuple(self):
        """Test conversion to tuple."""
        pos = Position(3, 5)
        assert pos.to_tuple() == (3, 5)

    def test_wrap_within_bounds(self):
        """Test wrap within bounds."""
        pos = Position(5, 5)
        result = pos.wrap(10, 10)
        assert result.x == 5
        assert result.y == 5

    def test_wrap_exceeds_width(self):
        """Test wrap when exceeds width."""
        pos = Position(15, 5)
        result = pos.wrap(10, 10)
        assert result.x == 5

    def test_wrap_negative(self):
        """Test wrap with negative values."""
        pos = Position(-3, -2)
        result = pos.wrap(10, 10)
        assert result.x == 7
        assert result.y == 8

    def test_wrap_zero(self):
        """Test wrap at zero."""
        pos = Position(0, 0)
        result = pos.wrap(10, 10)
        assert result.x == 0
        assert result.y == 0

    def test_is_within_true(self):
        """Test is_within returns True."""
        pos = Position(5, 5)
        assert pos.is_within(10, 10) is True

    def test_is_within_false_x(self):
        """Test is_within returns False for x out of bounds."""
        pos = Position(15, 5)
        assert pos.is_within(10, 10) is False

    def test_is_within_false_y(self):
        """Test is_within returns False for y out of bounds."""
        pos = Position(5, 15)
        assert pos.is_within(10, 10) is False

    def test_is_within_edge_case(self):
        """Test is_within at boundary."""
        pos = Position(9, 9)
        assert pos.is_within(10, 10) is True

    def test_is_within_negative(self):
        """Test is_within with negative values."""
        pos = Position(-1, 5)
        assert pos.is_within(10, 10) is False

    def test_immutability(self):
        """Test position is immutable (frozen dataclass)."""
        pos = Position(5, 5)
        with pytest.raises(Exception):
            pos.x = 10  # type: ignore[misc]

    def test_equality(self):
        """Test position equality."""
        pos1 = Position(5, 5)
        pos2 = Position(5, 5)
        pos3 = Position(5, 6)
        assert pos1 == pos2
        assert pos1 != pos3

    def test_hashable(self):
        """Test position is hashable."""
        pos1 = Position(5, 5)
        pos2 = Position(5, 5)
        positions = {pos1, pos2}
        assert len(positions) == 1
