import random
from typing import Set, Optional
from utils.position import Position


class Food:
    """
    Food manager handling food generation and position.
    
    Attributes:
        width: Grid width
        height: Grid height
        position: Current food position
    """

    def __init__(self, width: int, height: int):
        """
        Initialize food manager.
        
        Args:
            width: Grid width
            height: Grid height
        """
        self.width = width
        self.height = height
        self.position: Position | None = None

    def spawn(self, occupied: Set[Position]) -> Position:
        """
        Spawn food at a random unoccupied position.
        
        Args:
            occupied: Set of occupied positions to avoid
            
        Returns:
            New food position
            
        Raises:
            ValueError: If no available positions
        """
        available = []
        for x in range(self.width):
            for y in range(self.height):
                pos = Position(x, y)
                if pos not in occupied:
                    available.append(pos)

        if not available:
            raise ValueError("No available positions for food")

        chosen = random.choice(available)
        self.position = chosen
        return chosen

    def is_at(self, pos: Position) -> bool:
        """
        Check if food is at given position.
        
        Args:
            pos: Position to check
            
        Returns:
            True if food is at position
        """
        return self.position is not None and self.position == pos

    def clear(self) -> None:
        """Remove food from grid."""
        self.position = None
