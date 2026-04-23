import tkinter as tk
from ui.start_page import StartPage
from ui.game_page import GamePage
from ui.end_page import EndPage
from config import GameConfig

class TypingDefenseGame:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('打字防御战')
        self.root.geometry(f'{GameConfig.WINDOW_WIDTH}x{GameConfig.WINDOW_HEIGHT}')
        self.root.resizable(False, False)
        self.root.configure(bg=GameConfig.COLORS['background'])
        
        self.current_page = None
        self.game_state = None
        self.difficulty = 'normal'
        
        self.show_start_page()
    
    def show_start_page(self):
        if self.current_page:
            self.current_page.destroy()
        
        self.current_page = StartPage(self.root, self)
        self.current_page.pack(fill=tk.BOTH, expand=True)
    
    def start_game(self, difficulty):
        self.difficulty = difficulty
        
        if self.current_page:
            self.current_page.destroy()
        
        self.current_page = GamePage(self.root, self, difficulty)
        self.current_page.pack(fill=tk.BOTH, expand=True)
    
    def end_game(self, final_score, level, game_stats=None):
        if self.current_page:
            self.current_page.destroy()
        
        self.current_page = EndPage(self.root, self, final_score, level, game_stats)
        self.current_page.pack(fill=tk.BOTH, expand=True)
    
    def restart_game(self):
        self.start_game(self.difficulty)
    
    def run(self):
        self.root.mainloop()

if __name__ == '__main__':
    game = TypingDefenseGame()
    game.run()
