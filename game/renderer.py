import curses
from typing import Optional
from game.snake import Snake
from game.food import Food
from config import (
    SNAKE_HEAD,
    SNAKE_BODY,
    FOOD,
    WALL,
    EMPTY,
    MAP_SIZES,
)


class Renderer:
    """
    Terminal renderer for drawing game graphics.
    
    Attributes:
        screen: Curses window object
        width: Game grid width
        height: Game grid height
    """

    def __init__(self, screen, width: int, height: int):
        """
        Initialize renderer.
        
        Args:
            screen: Curses standard window
            width: Game grid width
            height: Game grid height
        """
        self.screen = screen
        self.width = width
        self.height = height
        self._offset_x = 0
        self._offset_y = 0

    def setup(self) -> None:
        """Initialize curses settings."""
        curses.curs_set(0)
        self.screen.nodelay(True)
        self.screen.keypad(True)

        if curses.has_colors():
            curses.start_color()
            curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
            curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)
            curses.init_pair(3, curses.COLOR_CYAN, curses.COLOR_BLACK)
            curses.init_pair(4, curses.COLOR_YELLOW, curses.COLOR_BLACK)

    def calculate_offset(self) -> None:
        """Calculate drawing offset for centering."""
        max_y, max_x = self.screen.getmaxyx()
        self._offset_x = (max_x - self.width) // 2
        self._offset_y = (max_y - self.height) // 2

    def clear(self) -> None:
        """Clear the screen."""
        self.screen.clear()

    def draw_border(self) -> None:
        """Draw game border."""
        for x in range(self.width + 2):
            self.screen.addch(
                self._offset_y,
                self._offset_x + x,
                WALL,
                curses.color_pair(3) if curses.has_colors() else 0
            )
            self.screen.addch(
                self._offset_y + self.height + 1,
                self._offset_x + x,
                WALL,
                curses.color_pair(3) if curses.has_colors() else 0
            )

        for y in range(self.height):
            self.screen.addch(
                self._offset_y + y + 1,
                self._offset_x,
                WALL,
                curses.color_pair(3) if curses.has_colors() else 0
            )
            self.screen.addch(
                self._offset_y + y + 1,
                self._offset_x + self.width + 1,
                WALL,
                curses.color_pair(3) if curses.has_colors() else 0
            )

    def draw_snake(self, snake: Snake) -> None:
        """
        Draw the snake.
        
        Args:
            snake: Snake instance to draw
        """
        for i, pos in enumerate(snake.body):
            char = SNAKE_HEAD if i == 0 else SNAKE_BODY
            try:
                self.screen.addch(
                    self._offset_y + pos.y + 1,
                    self._offset_x + pos.x + 1,
                    char,
                    curses.color_pair(1) if curses.has_colors() else 0
                )
            except curses.error:
                pass

    def draw_food(self, food: Food) -> None:
        """
        Draw food.
        
        Args:
            food: Food instance to draw
        """
        if food.position:
            try:
                self.screen.addch(
                    self._offset_y + food.position.y + 1,
                    self._offset_x + food.position.x + 1,
                    FOOD,
                    curses.color_pair(2) if curses.has_colors() else 0
                )
            except curses.error:
                pass

    def draw_score(self, score: int, high_score: int) -> None:
        """
        Draw score display.
        
        Args:
            score: Current score
            high_score: High score
        """
        text = f"Score: {score}  High Score: {high_score}"
        try:
            self.screen.addstr(
                self._offset_y - 2,
                self._offset_x,
                text,
                curses.color_pair(4) if curses.has_colors() else 0
            )
        except curses.error:
            pass

    def draw_game_over(self, score: int) -> None:
        """
        Draw game over screen.
        
        Args:
            score: Final score
        """
        self.clear()
        lines = [
            "GAME OVER",
            "",
            f"Final Score: {score}",
            "",
            "Press ENTER to play again",
            "Press Q to quit",
        ]
        max_y, max_x = self.screen.getmaxyx()
        start_y = max_y // 2 - len(lines) // 2

        for i, line in enumerate(lines):
            x = (max_x - len(line)) // 2
            try:
                attr = curses.color_pair(2) if i == 0 else 0
                self.screen.addstr(start_y + i, x, line, attr)
            except curses.error:
                pass

    def draw_menu(self, map_sizes: dict, selected: int) -> None:
        """
        Draw main menu.
        
        Args:
            map_sizes: Available map sizes
            selected: Currently selected index
        """
        self.clear()
        max_y, max_x = self.screen.getmaxyx()

        title = "SNAKE GAME"
        title_y = max_y // 4
        title_x = (max_x - len(title)) // 2

        try:
            self.screen.addstr(
                title_y,
                title_x,
                title,
                curses.color_pair(1) if curses.has_colors() else 0
            )
        except curses.error:
            pass

        menu_y = title_y + 4
        size_keys = list(map_sizes.keys())

        for i, key in enumerate(size_keys):
            width, height = map_sizes[key]
            text = f"  {key.upper()} ({width}x{height})  "
            x = (max_x - len(text)) // 2

            attr = curses.A_REVERSE if i == selected else 0
            try:
                self.screen.addstr(menu_y + i * 2, x, text, attr)
            except curses.error:
                pass

        instructions = [
            "",
            "Use UP/DOWN to select",
            "Press ENTER to continue",
            "Press Q to quit",
        ]
        inst_y = menu_y + len(size_keys) * 2 + 2

        for i, line in enumerate(instructions):
            x = (max_x - len(line)) // 2
            try:
                self.screen.addstr(inst_y + i, x, line)
            except curses.error:
                pass

    def draw_difficulty_menu(self, difficulties: dict, selected: int, map_size_key: str) -> None:
        """
        Draw difficulty selection menu.
        
        Args:
            difficulties: Available difficulty levels
            selected: Currently selected index
            map_size_key: Selected map size key
        """
        self.clear()
        max_y, max_x = self.screen.getmaxyx()

        title = "选择难度"
        title_y = max_y // 4
        title_x = (max_x - len(title)) // 2

        try:
            self.screen.addstr(
                title_y,
                title_x,
                title,
                curses.color_pair(1) if curses.has_colors() else 0
            )
        except curses.error:
            pass

        map_info = f"地图: {map_size_key.upper()}"
        map_y = title_y + 2
        map_x = (max_x - len(map_info)) // 2
        try:
            self.screen.addstr(map_y, map_x, map_info)
        except curses.error:
            pass

        menu_y = title_y + 5
        diff_keys = list(difficulties.keys())

        for i, key in enumerate(diff_keys):
            diff = difficulties[key]
            text = f"  {diff['label']} (速度: {diff['speed']} FPS)  "
            x = (max_x - len(text)) // 2

            attr = curses.A_REVERSE if i == selected else 0
            try:
                self.screen.addstr(menu_y + i * 2, x, text, attr)
            except curses.error:
                pass

        instructions = [
            "",
            "Use UP/DOWN to select",
            "Press ENTER to start",
            "Press Q to go back",
        ]
        inst_y = menu_y + len(diff_keys) * 2 + 2

        for i, line in enumerate(instructions):
            x = (max_x - len(line)) // 2
            try:
                self.screen.addstr(inst_y + i, x, line)
            except curses.error:
                pass

    def draw_pause(self) -> None:
        """Draw pause overlay."""
        max_y, max_x = self.screen.getmaxyx()
        text = "PAUSED - Press P to resume"
        x = (max_x - len(text)) // 2
        y = max_y // 2

        try:
            self.screen.addstr(y, x, text, curses.A_REVERSE)
        except curses.error:
            pass

    def refresh(self) -> None:
        """Refresh screen display."""
        self.screen.refresh()
