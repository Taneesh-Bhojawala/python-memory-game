import random
import tkinter as tk
from tkinter import messagebox
from game_logic import MemoryGame
from datetime import datetime
from file_manager import ScoreManager

class MemoryGameUI:
    def __init__(self,root) -> None:
        self.root = root
        self.root.title("Memory Game")
        self.root.config(background="#353839")
        self.root.geometry("400x400+550+200")
        self.root.resizable(False,False)
        self.root.configure(highlightcolor="teal",highlightthickness=5)
        self.images={}
        self.button_grid = []
        self.main_menu()

    def main_menu(self) -> None:
        '''Displays the main menu'''

        for widget in self.root.winfo_children():
            widget.destroy()
        self.root.title("Memory Game")
        self.root.geometry("400x400+550+200")
        tk.Label(self.root, text="Memory Game", font=("Helvetica", 25,"bold","underline"),background="#353839",foreground="#fc7b03").pack(pady=15)
        tk.Button(self.root, text="NEW GAME", font=("Helvetica", 10,"bold"),command=self.ask_name,width=20,relief="solid",border="2").pack(pady=5)
        tk.Button(self.root, text="VIEW SCORE HISTORY", font=("Helvetica", 10,"bold"),command= self.view_scores,width=20, relief="solid",border="2").pack(pady=5)
        tk.Button(self.root, text="EXIT", font=("Helvetica", 10,"bold"),command=exit,width=20, relief="solid",border="2").pack(pady=5)
        tk.Label(self.root, text = "ABOUT THE GAME",background="#353839",foreground="#fc7b03",font=("Helvetica",18,"bold")).pack(pady=5)
        tk.Label(self.root, text = "You must flip two tiles at a time\n and try to match them.\nIf they match, they will stay upright\n else will be flipped back.",background="#353839",foreground="#98FF98",font=("Helvetica",14,"bold"),highlightbackground="#98FF98",highlightthickness="3").pack(pady=10)

    def new_game(self) -> None:
        '''Starts a new game'''

        self.instance = MemoryGame()
        self.button_grid = []
        game_window = tk.Toplevel(self.root)  # Necessary to use Toplevel to create a new child window so that images are associated with the window.
        game_window.geometry("670x720+415+50")
        game_window.resizable(False, False)
        game_window.config(bg="gold")
        game_window.title("Game")

        bottom_frame = tk.Frame(game_window,background="gold")
        bottom_frame.grid(row=4, column=0, columnspan=12)
        
        tk.Label(bottom_frame, text="MOVES:", font=("Helvetica", 25, "bold"), background="gold", foreground="blue").grid(row=0, column=0, padx = 10,pady=5)
        self.moves = tk.Label(bottom_frame, text=f"{self.instance.num_moves}", font=("Helvetica", 25, "bold"), background="gold", foreground="blue")
        self.moves.grid(row=0, column=1, padx = 10, pady=5)
        
        tk.Label(bottom_frame, text="TIME:", font=("Helvetica", 25, "bold"), background="gold", foreground="blue").grid(row=0, column=2, padx = 10,pady=5)
        self.time = tk.Label(bottom_frame, text="0.00", font=("Helvetica", 25, "bold"), background="gold", foreground="blue")
        self.time.grid(row=0, column=3, padx =10, pady=5)
        
        tk.Button(bottom_frame, text="EXIT", font=("Helvetica", 14,"bold"), command=game_window.destroy, relief="solid", border="2",padx=50,foreground="gold",background="red").grid(row=0, column=12,pady=5)

        self.generate_images()
        self.create_grid(game_window)
        self.show_initally()
        game_window.after(3000, lambda: self.start_game(game_window))
        game_window.focus_force()
        game_window.mainloop()

    def ask_name(self) -> None:
        '''Creates a window to ask for the player's name'''

        def limit_name(event) -> None:
            '''Limits the name to 15 characters'''

            current_name = self.name.get()
            if len(current_name) > 15:
                self.name.set(current_name[:15])

        ask_name_window = tk.Toplevel(self.root)
        ask_name_window.focus_force()
        ask_name_window.geometry("300x150+600+300")
        ask_name_window.resizable(False, False)
        ask_name_window.config(bg="#353839")
        ask_name_window.title("Enter Name")

        tk.Label(ask_name_window, text="Enter your name:", font=("Helvetica", 16, "bold"), background="#353839", foreground="#fc7b03").pack(pady=10)
        tk.Label(ask_name_window, text="Name should be less than 15 characters.", font=("Helvetica", 11, "bold"), background="#353839", foreground="#fc7b03").pack()

        self.name = tk.StringVar()
        self.name_entry = tk.Entry(ask_name_window, textvariable=self.name, font=("Helvetica", 14), width=15)
        self.name_entry.pack(padx=20)
        self.name_entry.focus_set()
        self.name_entry.bind("<KeyRelease>", limit_name)
        
        tk.Button(ask_name_window, text="Submit", font=("Helvetica", 10, "bold"), command=lambda: self.start_game_with_name(ask_name_window), relief="solid", border="2").pack(pady=10, padx=15)

    def start_game_with_name(self, ask_name_window) -> None:
        self.player_name = self.name.get()
        if self.player_name.strip():
            ask_name_window.destroy()
            self.new_game()
        else:
            if messagebox.showwarning("Invalid Name", "Please enter a valid name."):
                ask_name_window.focus_force()

    def start_game(self,game_window) -> None:
        '''Contains all required commands to start the game after the inital 3 seconds'''

        self.update()
        self.start_time = datetime.now()
        self.update_timer(game_window)

    def update_timer(self, game_window) -> None:
        '''Updates the timer every second'''
        
        timer = (datetime.now() - self.start_time).total_seconds()
        self.time.config(text=f"{float(timer):.2f}")
        if not self.instance.game_over():
            game_window.after(50, lambda: self.update_timer(game_window))
        else:
            self.time.config(text=f'{self.total_time:.2f}')
    
    def generate_images(self) -> None:
        '''Generates images for the game'''

        total_images = list(range(1,17))
        random.shuffle(total_images)
        for i in range(1,self.instance.size*self.instance.size//2+1):
            self.images[i] = tk.PhotoImage(file = f'images/{total_images[i-1]}.png')
        self.images["UNMATCHED"] = tk.PhotoImage(file = f'images/unmatched.png')

    def create_grid(self,game_window) -> None:
        '''Creates the grid for the game'''

        for i in range(self.instance.size):
            self.button_grid.append([])
            for j in range(self.instance.size):
                but = tk.Button(game_window,image = self.images[self.instance.tiles[i][j]],width=150,height=150,command= lambda row=i,col=j: self.flip_tiles(row, col,game_window))
                but.grid(row=i,column=j,padx=5,pady=5)
                self.button_grid[-1].append(but)
    
    def flip_tiles(self, row, col,game_window) -> None:
        '''Flips the tiles of the selected button'''

        self.instance.flip_tile(row,col)
        self.update()
        if len(self.instance.flipped_tiles) == 2:
            game_window.after(600, lambda: self.check_and_update(game_window))

    def show_initally(self) -> None:
        '''Shows the true value of tiles initially'''

        for i in range(self.instance.size):
            for j in range(self.instance.size):
                self.button_grid[i][j].config(image = self.images[self.instance.tiles[i][j]])

    def update(self) -> None:
        '''Updates the grid with the current state of the game'''

        for row in range(self.instance.size):
            for col in range(self.instance.size):
                current_tile = self.instance.tiles[row][col]
                if (row, col) in self.instance.flipped_tiles or (row, col) in self.instance.correct_tiles:
                    self.button_grid[row][col].config(image = self.images[current_tile])
                else:
                    self.button_grid[row][col].config(image = self.images["UNMATCHED"])
        self.moves.config(text=f"{self.instance.num_moves}")
    
    def check_and_update(self,game_window) -> None: #This Check and update method is made so that we can give some time to the user to see the flipped tiles before they are flipped back.
        '''Checks if the flipped tiles are a match and updates the grid'''

        self.instance.check_match()
        self.update()
        if self.instance.game_over():
            self.end_time = datetime.now()
            self.total_time = (self.end_time - self.start_time).total_seconds()
            ScoreManager().save_score(self.name.get(),self.instance.num_moves,f'{self.total_time:.2f}')
            self.update_timer(game_window)
            if messagebox.askyesno("GAME OVER", f"Moves: {self.instance.num_moves} Time: {self.total_time:.2f}\nWould you like to play again?"):
                game_window.destroy()
                self.new_game()
            else:
                game_window.destroy()
    
    def view_scores(self) -> None:
        '''Displays the score history of the game'''
        for widget in self.root.winfo_children():
            widget.destroy()
        self.root.title("Score History")
        self.root.geometry("600x500+500+200")
        scores = ScoreManager().get_score()
        tk.Label(self.root, text="Score History", font=("Helvetica", 24,'bold','underline'),foreground="#fc7b03",background="#353839").pack(pady=10)
        if scores:
            best_score = MemoryGame().best_games()
            frame = tk.Frame(self.root)
            frame.pack(pady=10)
            scrollbar = tk.Scrollbar(frame, orient= "vertical")
            score_table = tk.Listbox(frame, width=60, height=10, highlightbackground="blue", highlightthickness=3, font=("Courier", 11,'bold'), foreground="black", background="light green", yscrollcommand=scrollbar.set)
            scrollbar.config(command=score_table.yview)
            scrollbar.pack(side="right", fill="y")
            score_table.pack(side="top", fill="both", expand=True)
            for i in reversed(scores):
                name, moves, time = i
                score_table.insert(tk.END, f"  Name: {name:<15} | Moves: {moves:<4} | Time: {time} seconds")
            tk.Label(self.root, text=f'Least Moves: {best_score[1]} | Least Time: {best_score[0]}', font=("Helvetica", 18,'bold'), foreground="#fc7b03", background="#353839").pack(pady=10)
        else:
            tk.Label(self.root, text="No scores available.", font=("Helvetica", 16,'bold'), foreground="red", background="#353839").pack(pady=10)
        tk.Button(self.root, text="Back to Menu", command=self.main_menu, font=("Helvetica", 10,"bold"), relief="solid", border="2", width=20).pack(pady=10)