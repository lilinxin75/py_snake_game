#!/usr/bin/env python3
"""
Terminal-based Snake Game

A classic snake game running in the terminal window.
Use arrow keys or WASD to control the snake.
"""

import curses
import sys
from game.engine import GameEngine, GameState
from game.renderer import Renderer
from utils.input_handler import InputHandler
from utils.scoreboard import Scoreboard
from config import MAP_SIZES, DIFFICULTIES


def main(stdscr):
    """
    Main game loop.
    
    Args:
        stdscr: Curses standard window
    """
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.keypad(True)

    if curses.has_colors():
        curses.start_color()
        curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)
        curses.init_pair(3, curses.COLOR_CYAN, curses.COLOR_BLACK)
        curses.init_pair(4, curses.COLOR_YELLOW, curses.COLOR_BLACK)

    scoreboard = Scoreboard()
    engine = GameEngine()
    renderer = Renderer(stdscr, engine.width, engine.height)
    renderer.setup()
    input_handler = InputHandler(stdscr)

    size_keys = list(MAP_SIZES.keys())
    diff_keys = list(DIFFICULTIES.keys())
    selected = 1  # Default to 'medium'
    diff_selected = 1  # Default to 'normal'
    selected_map = 'medium'  # Track selected map size

    while True:
        if engine.state == GameState.MENU:
            renderer.draw_menu(MAP_SIZES, selected)
            renderer.refresh()

            cmd = input_handler.get_menu_input(timeout=100)
            if cmd == 'MENU_UP':
                selected = (selected - 1) % len(size_keys)
            elif cmd == 'MENU_DOWN':
                selected = (selected + 1) % len(size_keys)
            elif cmd == 'ENTER':
                selected_map = size_keys[selected]
                diff_selected = 1  # Reset to 'normal' for difficulty menu
                engine.state = GameState.DIFFICULTY_MENU
            elif cmd == 'QUIT':
                break

        elif hasattr(engine, 'state') and engine.state == GameState.DIFFICULTY_MENU:
            renderer.draw_difficulty_menu(DIFFICULTIES, diff_selected, selected_map)
            renderer.refresh()

            cmd = input_handler.get_menu_input(timeout=100)
            if cmd == 'MENU_UP':
                diff_selected = (diff_selected - 1) % len(diff_keys)
            elif cmd == 'MENU_DOWN':
                diff_selected = (diff_selected + 1) % len(diff_keys)
            elif cmd == 'ENTER':
                engine = GameEngine(selected_map, diff_keys[diff_selected])
                renderer = Renderer(stdscr, engine.width, engine.height)
                renderer.setup()
                engine.start()
            elif cmd == 'QUIT':
                engine.state = GameState.MENU

        elif engine.state == GameState.PLAYING:
            renderer.calculate_offset()
            renderer.clear()
            renderer.draw_border()
            renderer.draw_snake(engine.snake)
            renderer.draw_food(engine.food)
            renderer.draw_score(engine.score, scoreboard.get_high_score())
            renderer.refresh()

            cmd = input_handler.get_input(timeout=engine.get_delay_ms())

            if cmd in ('UP', 'DOWN', 'LEFT', 'RIGHT'):
                engine.handle_direction_input(cmd)
            elif cmd == 'PAUSE':
                engine.pause()
            elif cmd == 'QUIT':
                engine.state = GameState.MENU

            if not engine.update():
                if engine.is_game_over:
                    if scoreboard.is_high_score(engine.score):
                        scoreboard.save_score('PLAYER', engine.score)

        elif engine.state == GameState.PAUSED:
            renderer.draw_pause()
            renderer.refresh()

            cmd = input_handler.get_input(timeout=-1)
            if cmd == 'PAUSE':
                engine.resume()
            elif cmd == 'QUIT':
                engine.state = GameState.MENU

        elif engine.state == GameState.GAME_OVER:
            renderer.draw_game_over(engine.score)
            renderer.refresh()

            cmd = input_handler.get_input(timeout=-1)
            if cmd == 'ENTER':
                engine = GameEngine(engine.map_size_key, engine.difficulty_key)
                renderer = Renderer(stdscr, engine.width, engine.height)
                renderer.setup()
                engine.start()
            elif cmd == 'QUIT':
                engine.state = GameState.MENU


if __name__ == '__main__':
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        sys.exit(0)
