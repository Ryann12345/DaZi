import tkinter as tk
from tkinter import font
from config import GameConfig
from utils.data_manager import DataManager


class EndPage(tk.Frame):
    def __init__(self, parent, controller, final_score, level, game_stats=None):
        super().__init__(parent, bg=GameConfig.COLORS['background'])
        self.controller = controller
        self.final_score = final_score
        self.final_level = level
        self.game_stats = game_stats or {}
        self.is_new_record = DataManager.is_new_record(final_score)
        
        self._setup_fonts()
        self._create_widgets()
    
    def _setup_fonts(self):
        self.title_font = font.Font(family='Microsoft YaHei UI', size=42, weight='bold')
        self.subtitle_font = font.Font(family='Microsoft YaHei UI', size=16)
        self.score_font = font.Font(family='Microsoft YaHei UI', size=48, weight='bold')
        self.card_heading_font = font.Font(family='Microsoft YaHei UI', size=14, weight='bold')
        self.stat_label_font = font.Font(family='Microsoft YaHei UI', size=11)
        self.stat_value_font = font.Font(family='Microsoft YaHei UI', size=24, weight='bold')
        self.button_font = font.Font(family='Microsoft YaHei UI', size=16, weight='bold')
        self.label_font = font.Font(family='Microsoft YaHei UI', size=13)
        self.small_font = font.Font(family='Microsoft YaHei UI', size=11)
    
    def _create_widgets(self):
        main_container = tk.Frame(self, bg=GameConfig.COLORS['background'])
        main_container.pack(expand=True, fill=tk.BOTH, padx=40, pady=30)
        
        title_section = tk.Frame(main_container, bg=GameConfig.COLORS['background'])
        title_section.pack(pady=(0, 15))
        
        game_over_label = tk.Label(
            title_section,
            text='游戏结束',
            font=self.title_font,
            fg=GameConfig.COLORS['text_light'],
            bg=GameConfig.COLORS['background']
        )
        game_over_label.pack()
        
        title_underline = tk.Frame(
            title_section,
            bg=GameConfig.COLORS['health_danger'],
            height=3,
            width=180
        )
        title_underline.pack(pady=(10, 0))
        
        if self.is_new_record:
            record_frame = tk.Frame(main_container, bg=GameConfig.COLORS['highlight'], padx=25, pady=10)
            record_frame.pack(pady=(0, 20))
            
            record_icon = tk.Label(
                record_frame,
                text='🏆',
                font=('Segoe UI Emoji', 24),
                bg=GameConfig.COLORS['highlight']
            )
            record_icon.pack(side=tk.LEFT)
            
            record_label = tk.Label(
                record_frame,
                text='新纪录！',
                font=font.Font(family='Microsoft YaHei UI', size=20, weight='bold'),
                fg='#ffffff',
                bg=GameConfig.COLORS['highlight']
            )
            record_label.pack(side=tk.LEFT, padx=(10, 0))
        
        score_card = tk.Frame(
            main_container,
            bg=GameConfig.COLORS['card_bg'],
            highlightbackground=GameConfig.COLORS['card_border'],
            highlightthickness=1
        )
        score_card.pack(pady=(0, 15), fill=tk.X)
        
        score_card_inner = tk.Frame(score_card, bg=GameConfig.COLORS['card_bg'], padx=30, pady=25)
        score_card_inner.pack(fill=tk.BOTH)
        
        score_header = tk.Frame(score_card_inner, bg=GameConfig.COLORS['card_bg'])
        score_header.pack(fill=tk.X)
        
        score_icon = tk.Label(
            score_header,
            text='🎯',
            font=('Segoe UI Emoji', 20),
            bg=GameConfig.COLORS['card_bg']
        )
        score_icon.pack(side=tk.LEFT)
        
        score_title = tk.Label(
            score_header,
            text='最终得分',
            font=self.card_heading_font,
            fg=GameConfig.COLORS['text_light'],
            bg=GameConfig.COLORS['card_bg']
        )
        score_title.pack(side=tk.LEFT, padx=(10, 0))
        
        final_score_label = tk.Label(
            score_card_inner,
            text=f'{self.final_score}',
            font=self.score_font,
            fg=GameConfig.COLORS['combo_text'],
            bg=GameConfig.COLORS['card_bg']
        )
        final_score_label.pack(pady=(15, 0))
        
        stats_section = tk.Frame(main_container, bg=GameConfig.COLORS['background'])
        stats_section.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        left_column = tk.Frame(stats_section, bg=GameConfig.COLORS['background'])
        left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))
        
        right_column = tk.Frame(stats_section, bg=GameConfig.COLORS['background'])
        right_column.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(8, 0))
        
        words_cleared = self.game_stats.get('words_cleared', 0)
        words_missed = self.game_stats.get('words_missed', 0)
        max_combo = self.game_stats.get('max_combo', 0)
        accuracy = self.game_stats.get('accuracy', 0)
        difficulty = self.game_stats.get('difficulty', self.controller.difficulty)
        
        self._create_stat_card(left_column, '📈', '达到等级', f'{self.final_level}', GameConfig.COLORS['highlight'])
        self._create_stat_card(left_column, '✅', '击中单词', f'{words_cleared}', GameConfig.COLORS['health_good'])
        self._create_stat_card(right_column, '❌', '漏掉单词', f'{words_missed}', GameConfig.COLORS['health_danger'])
        self._create_stat_card(right_column, '🔥', '最高连击', f'{max_combo}', GameConfig.COLORS['combo_text'])
        
        bottom_stats = tk.Frame(main_container, bg=GameConfig.COLORS['background'])
        bottom_stats.pack(fill=tk.X, pady=(0, 15))
        
        accuracy_color = GameConfig.COLORS['health_good'] if accuracy >= 0.8 else (GameConfig.COLORS['health_warning'] if accuracy >= 0.5 else GameConfig.COLORS['health_danger'])
        
        self._create_stat_card(bottom_stats, '🎯', '准确率', f'{accuracy*100:.1f}%', accuracy_color, side=tk.LEFT, padx=(0, 8))
        self._create_stat_card(bottom_stats, '⚡', '游戏难度', GameConfig.DIFFICULTY_SETTINGS[difficulty]['name'], GameConfig.COLORS['text'], side=tk.RIGHT, padx=(8, 0))
        
        max_score = DataManager.get_max_score()
        max_score_frame = tk.Frame(main_container, bg=GameConfig.COLORS['background'])
        max_score_frame.pack(pady=(0, 15))
        
        max_score_label = tk.Label(
            max_score_frame,
            text=f'🏆 历史最高分: {max_score}',
            font=self.label_font,
            fg=GameConfig.COLORS['combo_text'],
            bg=GameConfig.COLORS['background']
        )
        max_score_label.pack()
        
        button_frame = tk.Frame(main_container, bg=GameConfig.COLORS['background'])
        button_frame.pack(pady=(10, 0))
        
        self.restart_button = tk.Button(
            button_frame,
            text='🔄 再来一局',
            font=self.button_font,
            fg='#ffffff',
            bg=GameConfig.COLORS['button'],
            activebackground=GameConfig.COLORS['button_hover'],
            activeforeground='#ffffff',
            cursor='hand2',
            relief=tk.FLAT,
            padx=30,
            pady=15,
            command=self._restart_game
        )
        self.restart_button.pack(side=tk.LEFT, padx=(0, 15))
        
        self.home_button = tk.Button(
            button_frame,
            text='🏠 返回主页',
            font=self.button_font,
            fg='#ffffff',
            bg=GameConfig.COLORS['highlight'],
            activebackground=GameConfig.COLORS['highlight_hover'],
            activeforeground='#ffffff',
            cursor='hand2',
            relief=tk.FLAT,
            padx=30,
            pady=15,
            command=self._go_home
        )
        self.home_button.pack(side=tk.LEFT, padx=(15, 0))
        
        self.restart_button.bind('<Enter>', lambda e: self.restart_button.config(bg=GameConfig.COLORS['button_hover']))
        self.restart_button.bind('<Leave>', lambda e: self.restart_button.config(bg=GameConfig.COLORS['button']))
        self.home_button.bind('<Enter>', lambda e: self.home_button.config(bg=GameConfig.COLORS['highlight_hover']))
        self.home_button.bind('<Leave>', lambda e: self.home_button.config(bg=GameConfig.COLORS['highlight']))
        
        help_frame = tk.Frame(main_container, bg=GameConfig.COLORS['background'])
        help_frame.pack(pady=(15, 0))
        
        help_text = '按 R 键重新开始 | 按 H 键返回主页'
        help_label = tk.Label(
            help_frame,
            text=help_text,
            font=self.small_font,
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['background']
        )
        help_label.pack()
        
        self._bind_shortcuts()
    
    def _create_stat_card(self, parent, icon, title, value, color, side=tk.TOP, padx=(0, 0)):
        card = tk.Frame(
            parent,
            bg=GameConfig.COLORS['card_bg'],
            highlightbackground=GameConfig.COLORS['card_border'],
            highlightthickness=1
        )
        if side == tk.TOP:
            card.pack(fill=tk.X, pady=(0, 8))
        else:
            card.pack(side=side, fill=tk.X, expand=True, padx=padx)
        
        card_inner = tk.Frame(card, bg=GameConfig.COLORS['card_bg'], padx=15, pady=12)
        card_inner.pack(fill=tk.BOTH)
        
        icon_label = tk.Label(
            card_inner,
            text=icon,
            font=('Segoe UI Emoji', 16),
            bg=GameConfig.COLORS['card_bg']
        )
        icon_label.pack(side=tk.LEFT)
        
        text_frame = tk.Frame(card_inner, bg=GameConfig.COLORS['card_bg'])
        text_frame.pack(side=tk.LEFT, padx=(10, 0), fill=tk.X, expand=True)
        
        title_label = tk.Label(
            text_frame,
            text=title,
            font=self.stat_label_font,
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['card_bg']
        )
        title_label.pack(anchor=tk.W)
        
        value_label = tk.Label(
            text_frame,
            text=value,
            font=self.stat_value_font,
            fg=color,
            bg=GameConfig.COLORS['card_bg']
        )
        value_label.pack(anchor=tk.W)
    
    def _bind_shortcuts(self):
        self.bind_all('r', lambda event: self._restart_game())
        self.bind_all('R', lambda event: self._restart_game())
        self.bind_all('h', lambda event: self._go_home())
        self.bind_all('H', lambda event: self._go_home())
    
    def _restart_game(self):
        self.controller.restart_game()
    
    def _go_home(self):
        self.controller.show_start_page()
