import tkinter as tk
from tkinter import font
from config import GameConfig
from utils.data_manager import DataManager

class StartPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=GameConfig.COLORS['background'])
        self.controller = controller
        
        self._setup_fonts()
        self._create_widgets()
    
    def _setup_fonts(self):
        self.title_font = font.Font(family='Microsoft YaHei', size=42, weight='bold')
        self.subtitle_font = font.Font(family='Microsoft YaHei', size=14)
        self.heading_font = font.Font(family='Microsoft YaHei', size=16, weight='bold')
        self.label_font = font.Font(family='Microsoft YaHei', size=12)
        self.button_font = font.Font(family='Microsoft YaHei', size=16, weight='bold')
        self.hint_font = font.Font(family='Microsoft YaHei', size=11)
    
    def _create_widgets(self):
        container = tk.Frame(self, bg=GameConfig.COLORS['background'])
        container.pack(expand=True)
        
        title_container = tk.Frame(container, bg=GameConfig.COLORS['background'])
        title_container.pack(pady=(0, 5))
        
        title_label = tk.Label(
            title_container,
            text='打字防御战',
            font=self.title_font,
            fg=GameConfig.COLORS['text'],
            bg=GameConfig.COLORS['background']
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            container,
            text='快速输入单词，消灭来袭的敌人！',
            font=self.subtitle_font,
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['background']
        )
        subtitle_label.pack(pady=(0, 40))
        
        max_score = DataManager.get_max_score()
        if max_score > 0:
            score_container = tk.Frame(container, bg=GameConfig.COLORS['status_card_bg'], padx=30, pady=12)
            score_container.pack(pady=(0, 30))
            
            score_heading = tk.Label(
                score_container,
                text='历史最高分',
                font=self.hint_font,
                fg=GameConfig.COLORS['text_secondary'],
                bg=GameConfig.COLORS['status_card_bg']
            )
            score_heading.pack()
            
            score_value = tk.Label(
                score_container,
                text=f'{max_score}',
                font=self.heading_font,
                fg=GameConfig.COLORS['combo_text'],
                bg=GameConfig.COLORS['status_card_bg']
            )
            score_value.pack()
        
        difficulty_heading = tk.Label(
            container,
            text='选择难度',
            font=self.heading_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['background']
        )
        difficulty_heading.pack(pady=(0, 15))
        
        self.selected_difficulty = tk.StringVar(value='normal')
        
        difficulty_frame = tk.Frame(container, bg=GameConfig.COLORS['background'])
        difficulty_frame.pack(pady=(0, 35))
        
        difficulties = [
            ('easy', '简单', '适合新手', GameConfig.COLORS['health_good']),
            ('normal', '普通', '标准挑战', GameConfig.COLORS['combo_text']),
            ('hard', '困难', '高手模式', GameConfig.COLORS['health_danger'])
        ]
        
        for value, text, desc, color in difficulties:
            rb_frame = tk.Frame(difficulty_frame, bg=GameConfig.COLORS['background'])
            rb_frame.pack(side=tk.LEFT, padx=20)
            
            rb = tk.Radiobutton(
                rb_frame,
                text=text,
                variable=self.selected_difficulty,
                value=value,
                font=self.label_font,
                fg=color,
                bg=GameConfig.COLORS['background'],
                selectcolor=GameConfig.COLORS['highlight'],
                activebackground=GameConfig.COLORS['background'],
                activeforeground=color,
                cursor='hand2',
                indicatoron=0,
                width=10,
                height=1,
                relief=tk.FLAT,
                highlightbackground=GameConfig.COLORS['highlight'],
                highlightcolor=color,
                highlightthickness=2
            )
            rb.pack(pady=(0, 3))
            
            desc_label = tk.Label(
                rb_frame,
                text=desc,
                font=self.hint_font,
                fg=GameConfig.COLORS['text_secondary'],
                bg=GameConfig.COLORS['background']
            )
            desc_label.pack()
        
        start_button = tk.Button(
            container,
            text='开始游戏',
            font=self.button_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['button'],
            activebackground=GameConfig.COLORS['button_hover'],
            activeforeground=GameConfig.COLORS['word_text'],
            cursor='hand2',
            width=18,
            height=2,
            relief=tk.FLAT,
            command=self._start_game
        )
        start_button.pack(pady=10)
        
        help_frame = tk.Frame(container, bg=GameConfig.COLORS['status_card_bg'], padx=25, pady=15)
        help_frame.pack(pady=(35, 0))
        
        help_heading = tk.Label(
            help_frame,
            text='操作说明',
            font=self.heading_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        help_heading.pack(pady=(0, 10))
        
        help_items = [
            ('⌨️', '输入框中输入掉落的单词'),
            ('↵', '按回车键确认输入'),
            ('⎵', '按空格键暂停/继续游戏')
        ]
        
        for icon, text in help_items:
            item_frame = tk.Frame(help_frame, bg=GameConfig.COLORS['status_card_bg'])
            item_frame.pack(anchor=tk.W, pady=2)
            
            icon_label = tk.Label(
                item_frame,
                text=icon,
                font=self.label_font,
                bg=GameConfig.COLORS['status_card_bg']
            )
            icon_label.pack(side=tk.LEFT)
            
            text_label = tk.Label(
                item_frame,
                text=text,
                font=self.hint_font,
                fg=GameConfig.COLORS['text_secondary'],
                bg=GameConfig.COLORS['status_card_bg']
            )
            text_label.pack(side=tk.LEFT, padx=(8, 0))
    
    def _start_game(self):
        difficulty = self.selected_difficulty.get()
        self.controller.start_game(difficulty)
