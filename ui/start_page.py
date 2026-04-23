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
        self.title_font = font.Font(family='Microsoft YaHei UI', size=48, weight='bold')
        self.subtitle_font = font.Font(family='Microsoft YaHei UI', size=16)
        self.heading_font = font.Font(family='Microsoft YaHei UI', size=20, weight='bold')
        self.card_heading_font = font.Font(family='Microsoft YaHei UI', size=14, weight='bold')
        self.label_font = font.Font(family='Microsoft YaHei UI', size=13)
        self.button_font = font.Font(family='Microsoft YaHei UI', size=18, weight='bold')
        self.hint_font = font.Font(family='Microsoft YaHei UI', size=12)
        self.small_font = font.Font(family='Microsoft YaHei UI', size=11)
        self.score_font = font.Font(family='Microsoft YaHei UI', size=32, weight='bold')
    
    def _create_widgets(self):
        main_container = tk.Frame(self, bg=GameConfig.COLORS['background'])
        main_container.pack(expand=True, fill=tk.BOTH, padx=40, pady=30)
        
        title_section = tk.Frame(main_container, bg=GameConfig.COLORS['background'])
        title_section.pack(pady=(0, 20))
        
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
            height=3,
            width=200
        )
        title_underline.pack(pady=(15, 0))
        
        subtitle_label = tk.Label(
            title_section,
            text='快速输入单词，消灭来袭的敌人！',
            font=self.subtitle_font,
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['background']
        )
        subtitle_label.pack(pady=(15, 0))
        
        content_section = tk.Frame(main_container, bg=GameConfig.COLORS['background'])
        content_section.pack(expand=True, fill=tk.BOTH)
        
        left_column = tk.Frame(content_section, bg=GameConfig.COLORS['background'])
        left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))
        
        right_column = tk.Frame(content_section, bg=GameConfig.COLORS['background'])
        right_column.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(15, 0))
        
        self._create_score_card(left_column)
        self._create_difficulty_selector(left_column)
        self._create_start_button(left_column)
        self._create_help_card(right_column)
    
    def _create_score_card(self, parent):
        max_score = DataManager.get_max_score()
        
        card = tk.Frame(
            parent,
            bg=GameConfig.COLORS['card_bg'],
            highlightbackground=GameConfig.COLORS['card_border'],
            highlightthickness=1
        )
        card.pack(fill=tk.X, pady=(0, 15))
        
        card_inner = tk.Frame(card, bg=GameConfig.COLORS['card_bg'], padx=25, pady=20)
        card_inner.pack(fill=tk.BOTH)
        
        header_frame = tk.Frame(card_inner, bg=GameConfig.COLORS['card_bg'])
        header_frame.pack(fill=tk.X)
        
        trophy_icon = tk.Label(
            header_frame,
            text='🏆',
            font=('Segoe UI Emoji', 20),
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
        title_label.pack(side=tk.LEFT, padx=(10, 0))
        
        score_value = tk.Label(
            card_inner,
            text=f'{max_score}' if max_score > 0 else '--',
            font=self.score_font,
            fg=GameConfig.COLORS['combo_text'] if max_score > 0 else GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['card_bg']
        )
        score_value.pack(pady=(15, 0))
        
        if max_score > 0:
            score_desc = tk.Label(
                card_inner,
                text=f'继续努力，打破自己的记录！',
                font=self.small_font,
                fg=GameConfig.COLORS['text_secondary'],
                bg=GameConfig.COLORS['card_bg']
            )
            score_desc.pack(pady=(5, 0))
        else:
            score_desc = tk.Label(
                card_inner,
                text='还没有记录，开始你的第一场游戏吧！',
                font=self.small_font,
                fg=GameConfig.COLORS['text_secondary'],
                bg=GameConfig.COLORS['card_bg']
            )
            score_desc.pack(pady=(5, 0))
    
    def _create_difficulty_selector(self, parent):
        card = tk.Frame(
            parent,
            bg=GameConfig.COLORS['card_bg'],
            highlightbackground=GameConfig.COLORS['card_border'],
            highlightthickness=1
        )
        card.pack(fill=tk.X, pady=(0, 15))
        
        card_inner = tk.Frame(card, bg=GameConfig.COLORS['card_bg'], padx=25, pady=20)
        card_inner.pack(fill=tk.BOTH)
        
        header_frame = tk.Frame(card_inner, bg=GameConfig.COLORS['card_bg'])
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        difficulty_icon = tk.Label(
            header_frame,
            text='⚡',
            font=('Segoe UI Emoji', 20),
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
        title_label.pack(side=tk.LEFT, padx=(10, 0))
        
        self.selected_difficulty = tk.StringVar(value='normal')
        
        buttons_frame = tk.Frame(card_inner, bg=GameConfig.COLORS['card_bg'])
        buttons_frame.pack(fill=tk.X)
        
        difficulties = [
            ('easy', '简单', '适合新手', GameConfig.COLORS['health_good'], '🌱'),
            ('normal', '普通', '标准挑战', GameConfig.COLORS['combo_text'], '⚔️'),
            ('hard', '困难', '高手模式', GameConfig.COLORS['health_danger'], '🔥')
        ]
        
        for value, text, desc, color, icon in difficulties:
            btn_frame = tk.Frame(buttons_frame, bg=GameConfig.COLORS['card_bg'])
            btn_frame.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 8))
            
            btn = tk.Button(
                btn_frame,
                text=f'{icon} {text}',
                font=self.label_font,
                fg=color,
                bg=GameConfig.COLORS['card_bg'],
                activebackground=GameConfig.COLORS['card_hover'],
                activeforeground=color,
                cursor='hand2',
                relief=tk.FLAT,
                padx=15,
                pady=12,
                command=lambda v=value: self._select_difficulty(v)
            )
            btn.pack(fill=tk.X)
            self.difficulty_buttons[value] = btn
            
            btn.bind('<Enter>', lambda e, v=value: self._on_difficulty_enter(v))
            btn.bind('<Leave>', lambda e, v=value: self._on_difficulty_leave(v))
            
            desc_label = tk.Label(
                btn_frame,
                text=desc,
                font=self.small_font,
                fg=GameConfig.COLORS['text_secondary'],
                bg=GameConfig.COLORS['card_bg']
            )
            desc_label.pack(pady=(3, 0))
        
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
        button_frame.pack(fill=tk.X, pady=(0, 0))
        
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
            padx=40,
            pady=18,
            command=self._start_game
        )
        self.start_button.pack(fill=tk.X)
        
        self.start_button.bind('<Enter>', self._on_start_enter)
        self.start_button.bind('<Leave>', self._on_start_leave)
        
        hint_label = tk.Label(
            button_frame,
            text='按 Enter 键快速开始',
            font=self.small_font,
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['background']
        )
        hint_label.pack(pady=(8, 0))
    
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
        
        card_inner = tk.Frame(card, bg=GameConfig.COLORS['card_bg'], padx=25, pady=20)
        card_inner.pack(fill=tk.BOTH, expand=True)
        
        header_frame = tk.Frame(card_inner, bg=GameConfig.COLORS['card_bg'])
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        help_icon = tk.Label(
            header_frame,
            text='📖',
            font=('Segoe UI Emoji', 20),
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
        title_label.pack(side=tk.LEFT, padx=(10, 0))
        
        help_items = [
            ('⌨️', '输入单词', '在输入框中输入屏幕上掉落的单词'),
            ('↵', '确认输入', '按回车键确认输入，消灭对应单词'),
            ('⎵', '暂停游戏', '按空格键暂停或继续游戏'),
            ('💥', '连击奖励', '连续击中单词获得连击加成'),
            ('⭐', '特殊单词', '金色=双倍分, 红心=回血, 雪花=减速')
        ]
        
        for icon, title, description in help_items:
            item_frame = tk.Frame(card_inner, bg=GameConfig.COLORS['card_bg'])
            item_frame.pack(fill=tk.X, pady=(8, 0))
            
            icon_label = tk.Label(
                item_frame,
                text=icon,
                font=('Segoe UI Emoji', 18),
                bg=GameConfig.COLORS['card_bg'],
                fg=GameConfig.COLORS['highlight']
            )
            icon_label.pack(side=tk.LEFT)
            
            text_frame = tk.Frame(item_frame, bg=GameConfig.COLORS['card_bg'])
            text_frame.pack(side=tk.LEFT, padx=(12, 0), fill=tk.X, expand=True)
            
            title_label = tk.Label(
                text_frame,
                text=title,
                font=self.label_font,
                fg=GameConfig.COLORS['text_light'],
                bg=GameConfig.COLORS['card_bg']
            )
            title_label.pack(anchor=tk.W)
            
            desc_label = tk.Label(
                text_frame,
                text=description,
                font=self.small_font,
                fg=GameConfig.COLORS['text_secondary'],
                bg=GameConfig.COLORS['card_bg'],
                wraplength=250,
                justify=tk.LEFT
            )
            desc_label.pack(anchor=tk.W, pady=(2, 0))
        
        tip_frame = tk.Frame(card_inner, bg=GameConfig.COLORS['highlight'], padx=15, pady=12)
        tip_frame.pack(fill=tk.X, pady=(20, 0))
        
        tip_icon = tk.Label(
            tip_frame,
            text='💡',
            font=('Segoe UI Emoji', 14),
            bg=GameConfig.COLORS['highlight']
        )
        tip_icon.pack(side=tk.LEFT)
        
        tip_text = tk.Label(
            tip_frame,
            text='提示：输入单词的一部分会高亮显示匹配的单词，帮助你快速定位目标！',
            font=self.small_font,
            fg='#ffffff',
            bg=GameConfig.COLORS['highlight'],
            wraplength=260,
            justify=tk.LEFT
        )
        tip_text.pack(side=tk.LEFT, padx=(8, 0), fill=tk.X, expand=True)
    
    def _start_game(self):
        difficulty = self.selected_difficulty.get()
        self.controller.start_game(difficulty)
