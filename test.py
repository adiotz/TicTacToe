#random positioning using random
#numpy array for the board
#no user defined moves
#function 1: board definition
#function 2: empty space possibility
#function 3: assign random space
#function 4: evaluate for row win
#function 4: evaluate for coloumn win
#function 4: evaluate for diagonal win
#function 5: evaluate for who won checking all possible wins
#function 6: call the game

import numpy as np
import random
from time import sleep

#creating an empty[0] board
def createBoard():
    return (np.array([[0 ,0 ,0],
                      [0 ,0 ,0],          
                      [0 ,0 ,0]]))

#checking possible spaces to place
def emptySpace(board):
    l = []
    for i in range(len(board)):
        for j in range(len(board)):
            if board[i][j] == 0:
                l.append((i,j))
    return (l)

#assigning in empty spaces
def assignment(board, player):
    selection = emptySpace(board)
    assign = random.choice(selection)
    board[assign] = player
    return(board)

def row_win(board, player):
    for i in range(len(board)):
        win = True
        for j in range(len(board)):
            if board[i, j] != player:
                win = False
                continue
        if win == True:
            return(win)
    return win

def col_win(board, player):
    for i in range(len(board)):
        win = True
        for j in range(len(board)):
            if board[j][i] != player:
                win = False
                continue
        if win == True:
            return(win)
    return win

def dia_win(board, player):
    for x in range(len(board)):
        if board[x, x] != player:
            win = False
    if win:
        return win
    if win:
        y = 0
        for x in range(len(board)):
            y = len(board) - 1 - x
            if board[x, y] != player:
                win = False
    return win