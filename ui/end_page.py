import tkinter as tk
from tkinter import font
from config import GameConfig
from utils.data_manager import DataManager

class EndPage(tk.Frame):
    def __init__(self, parent, controller, final_score, level):
        super().__init__(parent, bg=GameConfig.COLORS['background'])
        self.controller = controller
        self.final_score = final_score
        self.final_level = level
        self.is_new_record = DataManager.is_new_record(final_score)
        
        self._create_widgets()
    
    def _create_widgets(self):
        title_font = font.Font(family='Arial', size=32, weight='bold')
        score_font = font.Font(family='Arial', size=24, weight='bold')
        button_font = font.Font(family='Arial', size=14, weight='bold')
        label_font = font.Font(family='Arial', size=12)
        
        game_over_label = tk.Label(
            self,
            text='游戏结束',
            font=title_font,
            fg=GameConfig.COLORS['text'],
            bg=GameConfig.COLORS['background']
        )
        game_over_label.pack(pady=(80, 10))
        
        if self.is_new_record:
            record_label = tk.Label(
                self,
                text='🎉 新纪录！🎉',
                font=font.Font(family='Arial', size=18, weight='bold'),
                fg=GameConfig.COLORS['health_good'],
                bg=GameConfig.COLORS['background']
            )
            record_label.pack(pady=(0, 20))
        
        score_frame = tk.Frame(self, bg=GameConfig.COLORS['highlight'])
        score_frame.pack(pady=20, padx=40, fill=tk.X)
        
        final_score_label = tk.Label(
            score_frame,
            text=f'最终分数: {self.final_score}',
            font=score_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['highlight']
        )
        final_score_label.pack(pady=20)
        
        stats_frame = tk.Frame(self, bg=GameConfig.COLORS['background'])
        stats_frame.pack(pady=10)
        
        level_label = tk.Label(
            stats_frame,
            text=f'达到等级: {self.final_level}',
            font=label_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['background']
        )
        level_label.pack(side=tk.LEFT, padx=30)
        
        max_score = DataManager.get_max_score()
        max_score_label = tk.Label(
            stats_frame,
            text=f'最高分: {max_score}',
            font=label_font,
            fg=GameConfig.COLORS['health_good'],
            bg=GameConfig.COLORS['background']
        )
        max_score_label.pack(side=tk.LEFT, padx=30)
        
        difficulty_label = tk.Label(
            stats_frame,
            text=f'难度: {GameConfig.DIFFICULTY_SETTINGS[self.controller.difficulty]["name"]}',
            font=label_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['background']
        )
        difficulty_label.pack(side=tk.LEFT, padx=30)
        
        button_frame = tk.Frame(self, bg=GameConfig.COLORS['background'])
        button_frame.pack(pady=40)
        
        restart_button = tk.Button(
            button_frame,
            text='再来一局',
            font=button_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['button'],
            activebackground=GameConfig.COLORS['button_hover'],
            activeforeground=GameConfig.COLORS['word_text'],
            cursor='hand2',
            width=15,
            height=2,
            command=self._restart_game
        )
        restart_button.pack(side=tk.LEFT, padx=20)
        
        home_button = tk.Button(
            button_frame,
            text='返回主页',
            font=button_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['highlight'],
            activebackground=GameConfig.COLORS['button_hover'],
            activeforeground=GameConfig.COLORS['word_text'],
            cursor='hand2',
            width=15,
            height=2,
            command=self._go_home
        )
        home_button.pack(side=tk.LEFT, padx=20)
        
        help_text = '按 R 键重新开始 | 按 H 键返回主页'
        help_label = tk.Label(
            self,
            text=help_text,
            font=('Arial', 10),
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['background']
        )
        help_label.pack(pady=(30, 0))
        
        self._bind_shortcuts()
    
    def _bind_shortcuts(self):
        self.bind_all('r', lambda event: self._restart_game())
        self.bind_all('R', lambda event: self._restart_game())
        self.bind_all('h', lambda event: self._go_home())
        self.bind_all('H', lambda event: self._go_home())
    
    def _restart_game(self):
        self.controller.restart_game()
    
    def _go_home(self):
        self.controller.show_start_page()
