import tkinter as tk
from tkinter import font
from config import GameConfig
from utils.data_manager import DataManager

class StartPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=GameConfig.COLORS['background'])
        self.controller = controller
        
        self._create_widgets()
    
    def _create_widgets(self):
        title_font = font.Font(family='Arial', size=36, weight='bold')
        subtitle_font = font.Font(family='Arial', size=14)
        button_font = font.Font(family='Arial', size=14, weight='bold')
        label_font = font.Font(family='Arial', size=12)
        
        title_label = tk.Label(
            self,
            text='打字防御战',
            font=title_font,
            fg=GameConfig.COLORS['text'],
            bg=GameConfig.COLORS['background']
        )
        title_label.pack(pady=(80, 10))
        
        subtitle_label = tk.Label(
            self,
            text='快速输入单词，消灭来袭的单词！',
            font=subtitle_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['background']
        )
        subtitle_label.pack(pady=(0, 40))
        
        max_score = DataManager.get_max_score()
        score_label = tk.Label(
            self,
            text=f'最高分: {max_score}',
            font=label_font,
            fg=GameConfig.COLORS['health_good'],
            bg=GameConfig.COLORS['background']
        )
        score_label.pack(pady=(0, 30))
        
        difficulty_label = tk.Label(
            self,
            text='选择难度:',
            font=label_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['background']
        )
        difficulty_label.pack(pady=(0, 10))
        
        self.selected_difficulty = tk.StringVar(value='normal')
        
        difficulty_frame = tk.Frame(self, bg=GameConfig.COLORS['background'])
        difficulty_frame.pack(pady=(0, 40))
        
        difficulties = [
            ('easy', '简单'),
            ('normal', '普通'),
            ('hard', '困难')
        ]
        
        for i, (value, text) in enumerate(difficulties):
            rb = tk.Radiobutton(
                difficulty_frame,
                text=text,
                variable=self.selected_difficulty,
                value=value,
                font=label_font,
                fg=GameConfig.COLORS['word_text'],
                bg=GameConfig.COLORS['background'],
                selectcolor=GameConfig.COLORS['highlight'],
                activebackground=GameConfig.COLORS['background'],
                activeforeground=GameConfig.COLORS['text'],
                cursor='hand2'
            )
            rb.pack(side=tk.LEFT, padx=20)
        
        start_button = tk.Button(
            self,
            text='开始游戏',
            font=button_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['button'],
            activebackground=GameConfig.COLORS['button_hover'],
            activeforeground=GameConfig.COLORS['word_text'],
            cursor='hand2',
            width=15,
            height=2,
            command=self._start_game
        )
        start_button.pack(pady=10)
        
        help_text = (
            '操作说明:\n'
            '• 输入框中输入掉落的单词\n'
            '• 按回车键确认输入\n'
            '• 按空格键暂停/继续游戏'
        )
        help_label = tk.Label(
            self,
            text=help_text,
            font=subtitle_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['background'],
            justify=tk.LEFT
        )
        help_label.pack(pady=(40, 0))
    
    def _start_game(self):
        difficulty = self.selected_difficulty.get()
        self.controller.start_game(difficulty)
