# -*- coding: utf-8 -*-
"""
Created on Fri Jun 12 18:38:41 2026

@author: asus
"""
import time

def print_the_sudoku(board):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            if board[i][j] == 0:
                print(".", end=" ")
            else:
                print(board[i][j], end=" ")
        print()

def is_valid(grid, r, c, k):
    not_in_row = k not in grid[r]
    not_in_column = k not in [grid[i][c] for i in range(9)]
    not_in_box = k not in [grid[i][j] for i in range(r//3*3, r//3*3+3) for j in range(c//3*3, c//3*3+3)]
    return not_in_row and not_in_column and not_in_box


def solve(grid, r=0, c=0):
    if r == 9:
        return True
    elif c == 9:
        return solve(grid, r+1, 0)
    elif grid[r][c] != 0:
        return solve(grid, r, c+1)
    else:
        for k in range(1, 10):
            if is_valid(grid, r, c, k):
                grid[r][c] = k
                if solve(grid, r, c+1):
                    return True
                grid[r][c] = 0
        return False
    
def try_solve(board):
    if solve(board):
        print_the_sudoku(board)
    else:
        print("❌ This Sudoku puzzle is unsolvable!")
        
        
def play_mode(board):
    time.sleep(0.5)
    print("\nLet's test one move together.")
    row = int(input("Enter row (1-9): ")) - 1
    col = int(input("Enter column (1-9): ")) - 1
    num = int(input("Enter number (1-9): "))
    
    time.sleep(1)
    if (0 <= row <= 8) and (0 <= col <= 8) and (1 <= num <= 9):
        if board[row][col] != 0:
            print("\nThat cell is already filled.")

        else:
            if is_valid(board, row, col, num):
                print("\nTrue: ٩(｡•́‿•̀｡)۶\n")
                print("This move is valid.\n")
                
                time.sleep(1)
                board[row][col] = num
                print_the_sudoku(board)

            else:
                print("\nFalse: (￢_￢;)\n")
                print("This move is not valid.\n")
                    
    else:
        print("\nPlease enter a valid number between 1 to 9")
    
    time.sleep(1)
    choice = input("Do you want to continue?:   ").strip().lower()
    if choice == "yes":
        play_mode(board)
    else:
        print("Giving up already, huh! Too bad...")
        time.sleep(1)
        try_solve(board)

                
def output(board):
    time.sleep(1)
    print_the_sudoku (board)
    print("\nType → solve for computer to solve the sudoku")
    print("Type → play to test one move together")
    
    time.sleep(1)
    choice = input("Your choice: ").strip().lower()
    
    time.sleep(1)
    if choice == "solve":
        try_solve(board)
    elif choice == "play":
        play_mode(board)
    else:
        print("wrong choice, try again")
        time.sleep(2)
        output(board)
            
################################

template_sudoku = [ 
    [8, 2, 5, 0, 7, 3, 9, 0, 4],
    [4, 9, 1, 8, 2, 5, 3, 6, 7],
    [0, 6, 7, 1, 4, 9, 5, 8, 2],
    [7, 3, 6, 5, 9, 2, 0, 4, 8],
    [5, 8, 2, 7, 0, 4, 6, 9, 3],
    [0, 4, 9, 3, 6, 8, 7, 2, 5],
    [9, 1, 0, 2, 5, 0, 8, 3, 6],
    [6, 7, 3, 4, 8, 1, 2, 5, 0],
    [0, 5, 8, 9, 3, 6, 4, 7, 1]
]

easy_sudoku = [
    [0, 1, 0, 0, 0, 2, 0, 0, 0],
    [3, 0, 0, 4, 5, 0, 1, 0, 2],
    [0, 0, 6, 3, 0, 0, 7, 0, 8],
    [8, 0, 9, 0, 0, 3, 0, 1, 0],
    [4, 0, 0, 0, 0, 0, 0, 0, 9],
    [0, 2, 0, 7, 0, 0, 5, 0, 3],
    [9, 0, 5, 0, 0, 4, 0, 2, 0],
    [1, 0, 7, 0, 8, 6, 0, 0, 4],
    [0, 0, 0, 9, 0, 0, 0, 3, 0]
]

moderate_sudoku = [
    [1, 2, 0, 0, 0, 0, 3, 0, 0],
    [0, 0, 4, 0, 0, 0, 5, 0, 6],
    [0, 0, 0, 1, 7, 0, 0, 0, 0],
    [3, 0, 0, 5, 0, 1, 0, 0, 4],
    [0, 0, 0, 8, 0, 7, 0, 0, 0],
    [7, 0, 0, 6, 0, 4, 0, 0, 9],
    [0, 0, 0, 0, 4, 2, 0, 0, 0],
    [5, 0, 9, 0, 0, 0, 1, 0, 0],
    [0, 0, 6, 0, 0, 0, 0, 8, 3]
]

hard_sudoku = [ 
    [0, 0, 1, 0, 0, 2, 3, 0, 0],
    [0, 4, 0, 0, 0, 5, 0, 0, 0],
    [0, 0, 0, 0, 6, 0, 0, 7, 0],
    [0, 3, 0, 0, 0, 0, 4, 0, 0],
    [6, 0, 0, 4, 0, 7, 0, 0, 2],
    [0, 0, 8, 0, 0, 0, 0, 9, 0],
    [0, 5, 0, 0, 4, 0, 0, 0, 0],
    [0, 0, 0, 9, 0, 0, 0, 8, 0],
    [0, 0, 7, 3, 0, 0, 1, 0, 0]
]

print ("Please choose a level \n")

time.sleep(1)
print (" („• ᴗ •„)       template")
print ("(－_－) zzZ       easy")
print("ദ്ദി(˵ •̀ ᴗ - ˵ )✧  moderate")
print ("ദ്ദി ༎ຶ‿༎ຶ )       hard")

time.sleep(2)
level = input("\nYour choice of level: ").strip().lower()

if level == "easy":
    output(easy_sudoku)       

elif level == "moderate":
    output(moderate_sudoku)

elif level == "hard":
    output(hard_sudoku)
        
elif level == "template":
    output(template_sudoku)
        
############################################