import tkinter as tk
from ui import MemoryGameUI

def main() -> None:
    root = tk.Tk()
    MemoryGameUI(root)
    root.mainloop()
if __name__ == "__main__":
    main()