import curses
from typing import Optional
from config import DIRECTIONS


class InputHandler:
    """
    Keyboard input handler converting key presses to game commands.
    """

    KEY_MAP = {
        curses.KEY_UP: 'UP',
        curses.KEY_DOWN: 'DOWN',
        curses.KEY_LEFT: 'LEFT',
        curses.KEY_RIGHT: 'RIGHT',
        ord('w'): 'UP',
        ord('W'): 'UP',
        ord('s'): 'DOWN',
        ord('S'): 'DOWN',
        ord('a'): 'LEFT',
        ord('A'): 'LEFT',
        ord('d'): 'RIGHT',
        ord('D'): 'RIGHT',
        ord('p'): 'PAUSE',
        ord('P'): 'PAUSE',
        ord('q'): 'QUIT',
        ord('Q'): 'QUIT',
        27: 'QUIT',
        ord('\n'): 'ENTER',
        ord('\r'): 'ENTER',
    }

    MENU_UP = 'MENU_UP'
    MENU_DOWN = 'MENU_DOWN'

    def __init__(self, screen):
        """
        Initialize input handler.
        
        Args:
            screen: Curses window
        """
        self.screen = screen

    def get_input(self, timeout: int = -1) -> Optional[str]:
        """
        Get input command.
        
        Args:
            timeout: Timeout in milliseconds (-1 for blocking)
            
        Returns:
            Command string or None if timeout
        """
        if timeout >= 0:
            self.screen.timeout(timeout)
        else:
            self.screen.timeout(-1)

        try:
            key = self.screen.getch()
            if key == -1:
                return None
            return self.KEY_MAP.get(key)
        except curses.error:
            return None

    def get_menu_input(self, timeout: int = -1) -> Optional[str]:
        """
        Get menu navigation input.
        
        Args:
            timeout: Timeout in milliseconds
            
        Returns:
            Menu command or None
        """
        if timeout >= 0:
            self.screen.timeout(timeout)
        else:
            self.screen.timeout(-1)

        try:
            key = self.screen.getch()
            if key == -1:
                return None

            if key in (curses.KEY_UP, ord('w'), ord('W')):
                return self.MENU_UP
            elif key in (curses.KEY_DOWN, ord('s'), ord('S')):
                return self.MENU_DOWN
            elif key in (ord('\n'), ord('\r')):
                return 'ENTER'
            elif key in (ord('q'), ord('Q'), 27):
                return 'QUIT'
            return None
        except curses.error:
            return None
