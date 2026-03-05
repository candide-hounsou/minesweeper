# tests/test_minesweeper.py

import pytest
from src import minesweeper

def test_module_exists():
    assert minesweeper

def test_place_mines():
    game = minesweeper.Minesweeper(3, 3, 2)
    game.place_mines()
    # TODO : Add assertions
    assert len(game.mines) == 2

def test_reveal():
    import random
    random.seed(0)
    game = minesweeper.Minesweeper(3, 3, 2)
    game.place_mines()
    game.reveal(2, 2)
    # TODO : Add assertions
    assert game.revealed == {(2, 2)}

def test_get_board():
    game = minesweeper.Minesweeper(3, 3, 2)
    board = game.get_board()
    # TODO : Add assertions
    assert isinstance(board, list)

def test_is_winner():
    game = minesweeper.Minesweeper(3, 3, 2)
    game.revealed = {(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0)}
    assert game.is_winner() == True

def test_restart():
    game = minesweeper.Minesweeper(3, 3, 2)
    game.reveal(0, 0)
    game.restart()
    # TODO : Add assertions
    assert len(game.revealed) == 0
    
