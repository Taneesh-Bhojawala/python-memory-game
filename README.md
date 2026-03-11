# Memory Game (Python Tkinter)

A desktop **Memory Matching Game** built using **Python and Tkinter**.  
The game challenges players to match pairs of tiles while minimizing moves and time. Scores are stored persistently so players can view their previous game results.

---

## Features

- Interactive **GUI built with Tkinter**
- **4×4 tile grid** with randomized tile placement
- Tile flipping and **pair matching logic**
- **Move counter and timer** to track performance
- **Initial tile preview** before gameplay begins
- **Persistent score tracking using CSV**
- **Score history viewer**
- Player name input with validation

---

## Tech Stack

- **Python**
- **Tkinter** (GUI framework)
- **CSV module** (persistent score storage)
- **Object-Oriented Programming (OOP)**

---
## Project Structure

```
memory-game/
│
├── main.py              # Entry point of the application
├── ui.py                # Handles GUI components and user interaction
├── game_logic.py        # Contains game rules and matching logic
├── file_manager.py      # Manages score storage and retrieval
├── scores.csv           # Stores player scores
│
├── images/              # Tile images used in the game
│   ├── 1.png
│   ├── 2.png
│   ├── ...
│   ├── 16.png
│   └── unmatched.png
│
└── README.md
```


---

## How the Game Works

1. The player enters their **name** before starting the game.
2. A **4×4 grid of tiles** is generated with randomized pairs.
3. All tiles are briefly revealed at the start to allow memorization.
4. The player flips **two tiles at a time**.
5. If the tiles match, they remain visible.
6. If they do not match, they flip back.
7. The game tracks:
   - **Number of moves**
   - **Elapsed time**
8. Once all pairs are matched, the player's score is saved.

---

## How to Run the Project

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/memory-game-python.git
cd memory-game-python
```

### Run the Application

```bash
python main.py
```
