import tkinter as tk
from tkinter import messagebox

def check_winner():
    for i in range(3):
        if buttons[i][0]["text"] == buttons[i][1]["text"] == buttons[i][2]["text"] != "":
            return True
        if buttons[0][i]["text"] == buttons[1][i]["text"] == buttons[2][i]["text"] != "":
            return True
    if buttons[0][0]["text"] == buttons[1][1]["text"] == buttons[2][2]["text"] != "":
        return True
    if buttons[0][2]["text"] == buttons[1][1]["text"] == buttons[2][0]["text"] != "":
        return True
    return False

def click(row, col):
    global turn
    if buttons[row][col]["text"] == "":
        buttons[row][col]["text"] = turn
        if check_winner():
            messagebox.showinfo("Game Over", f"Player {turn} wins!")
            root.quit()
        turn = "O" if turn == "X" else "X"

root = tk.Tk()
root.title("Tic-Tac-Toe")

turn = "X"
buttons = [[None]*3 for _ in range(3)]

for i in range(3):
    for j in range(3):
        buttons[i][j] = tk.Button(root, text="", width=10, height=3, command=lambda r=i, c=j: click(r, c))
        buttons[i][j].grid(row=i, column=j)

root.mainloop()
