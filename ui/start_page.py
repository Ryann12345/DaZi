import tkinter as tk
from tkinter import font
from config import GameConfig
from utils.data_manager import DataManager


class StartPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=GameConfig.COLORS['background'])
        self.controller = controller
        self.difficulty_buttons = {}
        
        self._setup_fonts()
        self._create_widgets()
    
    def _setup_fonts(self):
        self.title_font = font.Font(family='Microsoft YaHei UI', size=36, weight='bold')
        self.subtitle_font = font.Font(family='Microsoft YaHei UI', size=14)
        self.card_heading_font = font.Font(family='Microsoft YaHei UI', size=13, weight='bold')
        self.label_font = font.Font(family='Microsoft YaHei UI', size=12)
        self.button_font = font.Font(family='Microsoft YaHei UI', size=16, weight='bold')
        self.small_font = font.Font(family='Microsoft YaHei UI', size=10)
        self.score_font = font.Font(family='Microsoft YaHei UI', size=24, weight='bold')
        self.help_title_font = font.Font(family='Microsoft YaHei UI', size=11, weight='bold')
        self.help_desc_font = font.Font(family='Microsoft YaHei UI', size=10)
    
    def _create_widgets(self):
        main_container = tk.Frame(self, bg=GameConfig.COLORS['background'])
        main_container.pack(expand=True, fill=tk.BOTH, padx=30, pady=20)
        
        title_section = tk.Frame(main_container, bg=GameConfig.COLORS['background'])
        title_section.pack(pady=(0, 15))
        
        title_label = tk.Label(
            title_section,
            text='打字防御战',
            font=self.title_font,
            fg=GameConfig.COLORS['text_light'],
            bg=GameConfig.COLORS['background']
        )
        title_label.pack()
        
        title_underline = tk.Frame(
            title_section,
            bg=GameConfig.COLORS['highlight'],
            height=2,
            width=150
        )
        title_underline.pack(pady=(8, 0))
        
        subtitle_label = tk.Label(
            title_section,
            text='快速输入单词，消灭来袭的敌人！',
            font=self.subtitle_font,
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['background']
        )
        subtitle_label.pack(pady=(8, 0))
        
        content_section = tk.Frame(main_container, bg=GameConfig.COLORS['background'])
        content_section.pack(fill=tk.BOTH, expand=True)
        
        upper_section = tk.Frame(content_section, bg=GameConfig.COLORS['background'])
        upper_section.pack(fill=tk.BOTH, expand=True)
        
        left_upper = tk.Frame(upper_section, bg=GameConfig.COLORS['background'])
        left_upper.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        right_upper = tk.Frame(upper_section, bg=GameConfig.COLORS['background'])
        right_upper.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        max_score = DataManager.get_max_score()
        if max_score > 0:
            self._create_score_card(left_upper, max_score)
        
        self._create_difficulty_selector(left_upper if max_score == 0 else right_upper)
        
        self._create_help_card(right_upper if max_score > 0 else left_upper)
        
        button_section = tk.Frame(content_section, bg=GameConfig.COLORS['background'])
        button_section.pack(fill=tk.X, pady=(10, 0))
        
        self._create_start_button(button_section)
    
    def _create_score_card(self, parent, max_score):
        card = tk.Frame(
            parent,
            bg=GameConfig.COLORS['card_bg'],
            highlightbackground=GameConfig.COLORS['card_border'],
            highlightthickness=1
        )
        card.pack(fill=tk.X, pady=(0, 10))
        
        card_inner = tk.Frame(card, bg=GameConfig.COLORS['card_bg'], padx=15, pady=12)
        card_inner.pack(fill=tk.BOTH)
        
        header_frame = tk.Frame(card_inner, bg=GameConfig.COLORS['card_bg'])
        header_frame.pack(fill=tk.X)
        
        trophy_icon = tk.Label(
            header_frame,
            text='🏆',
            font=('Segoe UI Emoji', 16),
            bg=GameConfig.COLORS['card_bg']
        )
        trophy_icon.pack(side=tk.LEFT)
        
        title_label = tk.Label(
            header_frame,
            text='历史最高分',
            font=self.card_heading_font,
            fg=GameConfig.COLORS['text_light'],
            bg=GameConfig.COLORS['card_bg']
        )
        title_label.pack(side=tk.LEFT, padx=(8, 0))
        
        score_value = tk.Label(
            card_inner,
            text=f'{max_score}',
            font=self.score_font,
            fg=GameConfig.COLORS['combo_text'],
            bg=GameConfig.COLORS['card_bg']
        )
        score_value.pack(pady=(8, 0))
        
        score_desc = tk.Label(
            card_inner,
            text='继续努力，打破自己的记录！',
            font=self.small_font,
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['card_bg']
        )
        score_desc.pack(pady=(3, 0))
    
    def _create_difficulty_selector(self, parent):
        card = tk.Frame(
            parent,
            bg=GameConfig.COLORS['card_bg'],
            highlightbackground=GameConfig.COLORS['card_border'],
            highlightthickness=1
        )
        card.pack(fill=tk.X, pady=(0, 10))
        
        card_inner = tk.Frame(card, bg=GameConfig.COLORS['card_bg'], padx=15, pady=12)
        card_inner.pack(fill=tk.BOTH)
        
        header_frame = tk.Frame(card_inner, bg=GameConfig.COLORS['card_bg'])
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        difficulty_icon = tk.Label(
            header_frame,
            text='⚡',
            font=('Segoe UI Emoji', 16),
            bg=GameConfig.COLORS['card_bg']
        )
        difficulty_icon.pack(side=tk.LEFT)
        
        title_label = tk.Label(
            header_frame,
            text='选择难度',
            font=self.card_heading_font,
            fg=GameConfig.COLORS['text_light'],
            bg=GameConfig.COLORS['card_bg']
        )
        title_label.pack(side=tk.LEFT, padx=(8, 0))
        
        self.selected_difficulty = tk.StringVar(value='normal')
        
        buttons_frame = tk.Frame(card_inner, bg=GameConfig.COLORS['card_bg'])
        buttons_frame.pack(fill=tk.X)
        
        difficulties = [
            ('easy', '简单', GameConfig.COLORS['health_good'], '🌱'),
            ('normal', '普通', GameConfig.COLORS['combo_text'], '⚔️'),
            ('hard', '困难', GameConfig.COLORS['health_danger'], '🔥')
        ]
        
        for value, text, color, icon in difficulties:
            btn = tk.Button(
                buttons_frame,
                text=f'{icon} {text}',
                font=self.label_font,
                fg=color,
                bg=GameConfig.COLORS['card_bg'],
                activebackground=GameConfig.COLORS['card_hover'],
                activeforeground=color,
                cursor='hand2',
                relief=tk.FLAT,
                padx=12,
                pady=8,
                command=lambda v=value: self._select_difficulty(v)
            )
            btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
            self.difficulty_buttons[value] = btn
            
            btn.bind('<Enter>', lambda e, v=value: self._on_difficulty_enter(v))
            btn.bind('<Leave>', lambda e, v=value: self._on_difficulty_leave(v))
        
        self._update_difficulty_buttons()
    
    def _select_difficulty(self, value):
        self.selected_difficulty.set(value)
        self._update_difficulty_buttons()
    
    def _update_difficulty_buttons(self):
        selected = self.selected_difficulty.get()
        for value, btn in self.difficulty_buttons.items():
            if value == selected:
                btn.config(
                    bg=GameConfig.COLORS['highlight'],
                    fg='#ffffff',
                    relief=tk.FLAT
                )
            else:
                btn.config(
                    bg=GameConfig.COLORS['card_bg'],
                    fg=self._get_difficulty_color(value),
                    relief=tk.FLAT
                )
    
    def _get_difficulty_color(self, value):
        colors = {
            'easy': GameConfig.COLORS['health_good'],
            'normal': GameConfig.COLORS['combo_text'],
            'hard': GameConfig.COLORS['health_danger']
        }
        return colors.get(value, GameConfig.COLORS['text_light'])
    
    def _on_difficulty_enter(self, value):
        btn = self.difficulty_buttons[value]
        if self.selected_difficulty.get() != value:
            btn.config(bg=GameConfig.COLORS['card_hover'])
    
    def _on_difficulty_leave(self, value):
        self._update_difficulty_buttons()
    
    def _create_start_button(self, parent):
        button_frame = tk.Frame(parent, bg=GameConfig.COLORS['background'])
        button_frame.pack()
        
        self.start_button = tk.Button(
            button_frame,
            text='🎮 开始游戏',
            font=self.button_font,
            fg='#ffffff',
            bg=GameConfig.COLORS['button'],
            activebackground=GameConfig.COLORS['button_hover'],
            activeforeground='#ffffff',
            cursor='hand2',
            relief=tk.FLAT,
            padx=50,
            pady=15,
            command=self._start_game
        )
        self.start_button.pack()
        
        self.start_button.bind('<Enter>', self._on_start_enter)
        self.start_button.bind('<Leave>', self._on_start_leave)
        
        hint_label = tk.Label(
            button_frame,
            text='按 Enter 键快速开始',
            font=self.small_font,
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['background']
        )
        hint_label.pack(pady=(6, 0))
    
    def _on_start_enter(self, event):
        self.start_button.config(bg=GameConfig.COLORS['button_hover'])
    
    def _on_start_leave(self, event):
        self.start_button.config(bg=GameConfig.COLORS['button'])
    
    def _create_help_card(self, parent):
        card = tk.Frame(
            parent,
            bg=GameConfig.COLORS['card_bg'],
            highlightbackground=GameConfig.COLORS['card_border'],
            highlightthickness=1
        )
        card.pack(fill=tk.BOTH, expand=True)
        
        card_inner = tk.Frame(card, bg=GameConfig.COLORS['card_bg'], padx=15, pady=12)
        card_inner.pack(fill=tk.BOTH, expand=True)
        
        header_frame = tk.Frame(card_inner, bg=GameConfig.COLORS['card_bg'])
        header_frame.pack(fill=tk.X, pady=(0, 8))
        
        help_icon = tk.Label(
            header_frame,
            text='📖',
            font=('Segoe UI Emoji', 16),
            bg=GameConfig.COLORS['card_bg']
        )
        help_icon.pack(side=tk.LEFT)
        
        title_label = tk.Label(
            header_frame,
            text='操作说明',
            font=self.card_heading_font,
            fg=GameConfig.COLORS['text_light'],
            bg=GameConfig.COLORS['card_bg']
        )
        title_label.pack(side=tk.LEFT, padx=(8, 0))
        
        help_items = [
            ('⌨️', '输入单词', '输入屏幕上掉落的单词'),
            ('↵', '确认输入', '按回车消灭对应单词'),
            ('⎵', '暂停游戏', '按空格暂停或继续'),
            ('⭐', '特殊单词', '金色=双倍分, 红心=回血, 雪花=减速')
        ]
        
        for icon, title, description in help_items:
            item_frame = tk.Frame(card_inner, bg=GameConfig.COLORS['card_bg'])
            item_frame.pack(fill=tk.X, pady=(4, 0))
            
            icon_label = tk.Label(
                item_frame,
                text=icon,
                font=('Segoe UI Emoji', 14),
                bg=GameConfig.COLORS['card_bg'],
                width=2
            )
            icon_label.pack(side=tk.LEFT, anchor=tk.NW)
            
            text_frame = tk.Frame(item_frame, bg=GameConfig.COLORS['card_bg'])
            text_frame.pack(side=tk.LEFT, padx=(6, 0), fill=tk.X, expand=True)
            
            title_label = tk.Label(
                text_frame,
                text=title,
                font=self.help_title_font,
                fg=GameConfig.COLORS['text_light'],
                bg=GameConfig.COLORS['card_bg']
            )
            title_label.pack(anchor=tk.W)
            
            desc_label = tk.Label(
                text_frame,
                text=description,
                font=self.help_desc_font,
                fg=GameConfig.COLORS['text_secondary'],
                bg=GameConfig.COLORS['card_bg']
            )
            desc_label.pack(anchor=tk.W)
    
    def _start_game(self):
        difficulty = self.selected_difficulty.get()
        self.controller.start_game(difficulty)
