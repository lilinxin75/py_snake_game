from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class Position:
    """
    Immutable position class representing a coordinate in the game grid.
    
    Attributes:
        x: Horizontal coordinate (0-indexed from left)
        y: Vertical coordinate (0-indexed from top)
    """
    x: int
    y: int

    def __add__(self, other: 'Position') -> 'Position':
        """
        Add two positions together.
        
        Args:
            other: Another position to add
            
        Returns:
            New position representing the sum
        """
        return Position(self.x + other.x, self.y + other.y)

    def __sub__(self, other: 'Position') -> 'Position':
        """
        Subtract another position from this one.
        
        Args:
            other: Position to subtract
            
        Returns:
            New position representing the difference
        """
        return Position(self.x - other.x, self.y - other.y)

    def to_tuple(self) -> Tuple[int, int]:
        """
        Convert position to tuple.
        
        Returns:
            Tuple of (x, y) coordinates
        """
        return (self.x, self.y)

    def wrap(self, width: int, height: int) -> 'Position':
        """
        Wrap position around boundaries.
        
        Args:
            width: Grid width
            height: Grid height
            
        Returns:
            New position wrapped within boundaries
        """
        return Position(self.x % width, self.y % height)

    def is_within(self, width: int, height: int) -> bool:
        """
        Check if position is within given boundaries.
        
        Args:
            width: Grid width
            height: Grid height
            
        Returns:
            True if position is within boundaries
        """
        return 0 <= self.x < width and 0 <= self.y < height
