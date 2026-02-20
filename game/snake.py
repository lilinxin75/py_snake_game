from typing import List, Set, Optional
from utils.position import Position
from config import DIRECTIONS


class Snake:
    """
    Snake entity managing body positions and movement logic.
    
    Attributes:
        body: List of positions, body[0] is the head
        direction: Current movement direction
        is_alive: Whether the snake is alive
    """

    def __init__(self, start_pos: Position, initial_length: int = 3):
        """
        Initialize the snake.
        
        Args:
            start_pos: Starting position for the head
            initial_length: Initial snake length
        """
        self.body: List[Position] = [start_pos]
        self._grow_remaining = 0
        self._direction: str = 'RIGHT'
        self._next_direction: str = 'RIGHT'
        self.is_alive = True

        for i in range(1, initial_length):
            self.body.append(Position(start_pos.x - i, start_pos.y))

    @property
    def head(self) -> Position:
        """Get the head position."""
        return self.body[0]

    @property
    def direction(self) -> str:
        """Get current direction."""
        return self._direction

    @property
    def body_set(self) -> Set[Position]:
        """Get set of body positions (excluding head) for collision detection."""
        return set(self.body[1:])

    def set_direction(self, direction: str) -> bool:
        """
        Set movement direction.
        
        Args:
            direction: One of 'UP', 'DOWN', 'LEFT', 'RIGHT'
            
        Returns:
            True if direction was set successfully
        """
        if direction not in DIRECTIONS:
            return False

        opposite = {
            'UP': 'DOWN',
            'DOWN': 'UP',
            'LEFT': 'RIGHT',
            'RIGHT': 'LEFT',
        }

        if opposite.get(direction) == self._direction:
            return False

        self._next_direction = direction
        return True

    def move(self, width: int, height: int) -> Position:
        """
        Move the snake one step.
        
        Args:
            width: Grid width for boundary wrapping
            height: Grid height for boundary wrapping
            
        Returns:
            New head position after movement
        """
        self._direction = self._next_direction

        dx, dy = DIRECTIONS[self._direction]
        new_head = Position(self.head.x + dx, self.head.y + dy)
        new_head = new_head.wrap(width, height)

        self.body.insert(0, new_head)

        if self._grow_remaining > 0:
            self._grow_remaining -= 1
        else:
            self.body.pop()

        return new_head

    def grow(self, amount: int = 1) -> None:
        """
        Make the snake grow.
        
        Args:
            amount: Number of segments to grow
        """
        self._grow_remaining += amount

    def check_self_collision(self) -> bool:
        """
        Check if the head collides with the body.
        
        Returns:
            True if self-collision detected
        """
        return self.head in self.body_set

    def check_collision_with(self, positions: Set[Position]) -> bool:
        """
        Check if head collides with given positions.
        
        Args:
            positions: Set of positions to check against
            
        Returns:
            True if collision detected
        """
        return self.head in positions

    def __len__(self) -> int:
        """Get snake length."""
        return len(self.body)
