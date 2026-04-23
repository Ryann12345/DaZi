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
        
        self._create_widgets()
    
    def _create_widgets(self):
        title_font = font.Font(family='Arial', size=32, weight='bold')
        score_font = font.Font(family='Arial', size=28, weight='bold')
        stat_label_font = font.Font(family='Arial', size=10)
        stat_value_font = font.Font(family='Arial', size=20, weight='bold')
        button_font = font.Font(family='Arial', size=14, weight='bold')
        label_font = font.Font(family='Arial', size=12)
        
        title_frame = tk.Frame(self, bg=GameConfig.COLORS['background'])
        title_frame.pack(pady=(30, 5))
        
        game_over_label = tk.Label(
            title_frame,
            text='游戏结束',
            font=title_font,
            fg=GameConfig.COLORS['text'],
            bg=GameConfig.COLORS['background']
        )
        game_over_label.pack()
        
        if self.is_new_record:
            record_label = tk.Label(
                self,
                text='🏆 新纪录！',
                font=font.Font(family='Arial', size=20, weight='bold'),
                fg=GameConfig.COLORS['combo_text'],
                bg=GameConfig.COLORS['background']
            )
            record_label.pack(pady=(0, 15))
        
        score_frame = tk.Frame(
            self,
            bg=GameConfig.COLORS['status_card_bg'],
            padx=40,
            pady=15
        )
        score_frame.pack(pady=(10, 15))
        
        score_label_text = tk.Label(
            score_frame,
            text='最终得分',
            font=stat_label_font,
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        score_label_text.pack()
        
        final_score_label = tk.Label(
            score_frame,
            text=f'{self.final_score}',
            font=score_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        final_score_label.pack()
        
        stats_frame = tk.Frame(self, bg=GameConfig.COLORS['background'])
        stats_frame.pack(pady=10, padx=40, fill=tk.X)
        
        left_stats = tk.Frame(stats_frame, bg=GameConfig.COLORS['background'])
        left_stats.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        right_stats = tk.Frame(stats_frame, bg=GameConfig.COLORS['background'])
        right_stats.pack(side=tk.RIGHT, fill=tk.X, expand=True)
        
        words_cleared = self.game_stats.get('words_cleared', 0)
        words_missed = self.game_stats.get('words_missed', 0)
        max_combo = self.game_stats.get('max_combo', 0)
        accuracy = self.game_stats.get('accuracy', 0)
        difficulty = self.game_stats.get('difficulty', self.controller.difficulty)
        
        level_card = tk.Frame(left_stats, bg=GameConfig.COLORS['status_card_bg'], padx=20, pady=10)
        level_card.pack(pady=5, fill=tk.X)
        tk.Label(level_card, text='达到等级', font=stat_label_font, fg=GameConfig.COLORS['text_secondary'], bg=GameConfig.COLORS['status_card_bg']).pack()
        tk.Label(level_card, text=f'{self.final_level}', font=stat_value_font, fg=GameConfig.COLORS['word_text'], bg=GameConfig.COLORS['status_card_bg']).pack()
        
        cleared_card = tk.Frame(left_stats, bg=GameConfig.COLORS['status_card_bg'], padx=20, pady=10)
        cleared_card.pack(pady=5, fill=tk.X)
        tk.Label(cleared_card, text='击中单词', font=stat_label_font, fg=GameConfig.COLORS['text_secondary'], bg=GameConfig.COLORS['status_card_bg']).pack()
        tk.Label(cleared_card, text=f'{words_cleared}', font=stat_value_font, fg=GameConfig.COLORS['health_good'], bg=GameConfig.COLORS['status_card_bg']).pack()
        
        missed_card = tk.Frame(right_stats, bg=GameConfig.COLORS['status_card_bg'], padx=20, pady=10)
        missed_card.pack(pady=5, fill=tk.X)
        tk.Label(missed_card, text='漏掉单词', font=stat_label_font, fg=GameConfig.COLORS['text_secondary'], bg=GameConfig.COLORS['status_card_bg']).pack()
        tk.Label(missed_card, text=f'{words_missed}', font=stat_value_font, fg=GameConfig.COLORS['health_danger'], bg=GameConfig.COLORS['status_card_bg']).pack()
        
        combo_card = tk.Frame(right_stats, bg=GameConfig.COLORS['status_card_bg'], padx=20, pady=10)
        combo_card.pack(pady=5, fill=tk.X)
        tk.Label(combo_card, text='最高连击', font=stat_label_font, fg=GameConfig.COLORS['text_secondary'], bg=GameConfig.COLORS['status_card_bg']).pack()
        tk.Label(combo_card, text=f'{max_combo}', font=stat_value_font, fg=GameConfig.COLORS['combo_text'], bg=GameConfig.COLORS['status_card_bg']).pack()
        
        bottom_stats = tk.Frame(self, bg=GameConfig.COLORS['background'])
        bottom_stats.pack(pady=10, padx=40, fill=tk.X)
        
        accuracy_card = tk.Frame(bottom_stats, bg=GameConfig.COLORS['status_card_bg'], padx=20, pady=10)
        accuracy_card.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        tk.Label(accuracy_card, text='准确率', font=stat_label_font, fg=GameConfig.COLORS['text_secondary'], bg=GameConfig.COLORS['status_card_bg']).pack()
        
        accuracy_color = GameConfig.COLORS['health_good'] if accuracy >= 0.8 else (GameConfig.COLORS['health_warning'] if accuracy >= 0.5 else GameConfig.COLORS['health_danger'])
        tk.Label(accuracy_card, text=f'{accuracy*100:.1f}%', font=stat_value_font, fg=accuracy_color, bg=GameConfig.COLORS['status_card_bg']).pack()
        
        difficulty_card = tk.Frame(bottom_stats, bg=GameConfig.COLORS['status_card_bg'], padx=20, pady=10)
        difficulty_card.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(5, 0))
        
        tk.Label(difficulty_card, text='游戏难度', font=stat_label_font, fg=GameConfig.COLORS['text_secondary'], bg=GameConfig.COLORS['status_card_bg']).pack()
        tk.Label(difficulty_card, text=GameConfig.DIFFICULTY_SETTINGS[difficulty]['name'], font=stat_value_font, fg=GameConfig.COLORS['text'], bg=GameConfig.COLORS['status_card_bg']).pack()
        
        max_score = DataManager.get_max_score()
        max_score_label = tk.Label(
            self,
            text=f'历史最高分: {max_score}',
            font=label_font,
            fg=GameConfig.COLORS['combo_text'],
            bg=GameConfig.COLORS['background']
        )
        max_score_label.pack(pady=15)
        
        button_frame = tk.Frame(self, bg=GameConfig.COLORS['background'])
        button_frame.pack(pady=20)
        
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
            relief=tk.FLAT,
            command=self._restart_game
        )
        restart_button.pack(side=tk.LEFT, padx=15)
        
        home_button = tk.Button(
            button_frame,
            text='返回主页',
            font=button_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['highlight'],
            activebackground=GameConfig.COLORS['highlight_hover'],
            activeforeground=GameConfig.COLORS['word_text'],
            cursor='hand2',
            width=15,
            height=2,
            relief=tk.FLAT,
            command=self._go_home
        )
        home_button.pack(side=tk.LEFT, padx=15)
        
        help_text = '按 R 键重新开始 | 按 H 键返回主页'
        help_label = tk.Label(
            self,
            text=help_text,
            font=('Arial', 10),
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['background']
        )
        help_label.pack(pady=(15, 0))
        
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
