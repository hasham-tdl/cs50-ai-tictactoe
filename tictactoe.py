"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    player_x = 0
    player_o = 0

    for row in board:
        for position in row:
            if position == X:
                player_x += 1
            elif position == O:
                player_o += 1
    
    if player_x > player_o:
        return O
    else:
        return X


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    possible = set()

    for i,row in enumerate(board):
        for j,position in enumerate(row):
            if position == EMPTY:
                possible.add((i,j))

    return possible



def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    b = copy.deepcopy(board)
    symbol = player(b)
    i,j = action

    if b[i][j] != EMPTY:
        raise ValueError("Invalid Move")
    elif 0 > i > 2 or 0 > j > 2:
        raise ValueError('Invalid Move')
    else:
        b[i][j] = symbol

    return b


def winner(board):
    """
    Returns the winner of the game ('X' or 'O') if there is one, or None if there is no winner.
    """
    # Check rows for a winner
    for row in board:
        if row[0] == row[1] == row[2] and row[0] is not None:
            if row[0] == X:
                return 'X'
            else:
                return 'O' # Return the winning symbol ('X' or 'O')

    # Check columns for a winner
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] is not None:
            if board[0][col] == X:
                return 'X'
            else:
                return 'O' # Return the winning symbol ('X' or 'O')

    # Check diagonals for a winner
    # Top-left to bottom-right diagonal
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        if board[0][0] == X:
            return 'X'
        else: 
            return 'O'

    # Top-right to bottom-left diagonal
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        if board[0][2] == X:
            return 'X'
        else:
            return 'O'

    # No winner found
    return None



def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) != None:
        return True

    for row in board:
        for cell in row:
            if cell == EMPTY:
                return False
    return True

def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board) == X:
        return 1
    elif winner(board) == O:
        return -1
    else:
        return 0

def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    def max_value(board):
        v = float('-inf')
        if terminal(board):
            return utility(board)
        
        for action in actions(board):
            v = max(v, min_value(result(board,action)))
        return v

    def min_value(board):
        v = float('inf')
        if terminal(board):
            return utility(board)
        
        for action in actions(board):
            v = min(v,max_value(result(board,action)))
        return v
    
    if terminal(board):
        return None

    p = player(board)
    best_action = None

    if p == X:
        best_value = float('-inf')
        for action in actions(board):
            action_value = min_value(result(board,action))
            if action_value > best_value:
                best_value = action_value
                best_action = action

    else:
        best_value = float('inf')
        for action in actions(board):
            action_value = max_value(result(board,action))
            if action_value < best_value:
                best_value = action_value
                best_action = action


    return best_action
            
    

