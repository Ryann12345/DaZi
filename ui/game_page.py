import tkinter as tk
from tkinter import font
import random
import time
from config import GameConfig
from game import GameState, WordGenerator, FallingWord, EffectsManager, SpecialWord
from utils.data_manager import DataManager

class GamePage(tk.Frame):
    def __init__(self, parent, controller, difficulty):
        super().__init__(parent, bg=GameConfig.COLORS['background'])
        self.controller = controller
        self.game_state = GameState(difficulty)
        self.word_generator = WordGenerator()
        
        self.falling_words = []
        self.game_loop_id = None
        self.spawn_timer_id = None
        self.is_running = False
        
        self.effects_manager = None
        self.game_canvas = None
        
        self._create_widgets()
        self._bind_events()
    
    def _create_widgets(self):
        status_font = font.Font(family='Microsoft YaHei', size=11, weight='bold')
        score_font = font.Font(family='Microsoft YaHei', size=18, weight='bold')
        level_font = font.Font(family='Microsoft YaHei', size=12, weight='bold')
        input_font = font.Font(family='Microsoft YaHei', size=18)
        hint_font = font.Font(family='Microsoft YaHei', size=10)
        
        status_frame = tk.Frame(
            self,
            bg=GameConfig.COLORS['status_bar_bg'],
            height=GameConfig.STATUS_AREA_HEIGHT
        )
        status_frame.pack(fill=tk.X, pady=(0, 2))
        status_frame.pack_propagate(False)
        
        left_section = tk.Frame(status_frame, bg=GameConfig.COLORS['status_bar_bg'])
        left_section.pack(side=tk.LEFT, padx=15, fill=tk.Y)
        
        score_container = tk.Frame(
            left_section,
            bg=GameConfig.COLORS['status_card_bg'],
            padx=15,
            pady=5
        )
        score_container.pack(side=tk.LEFT, padx=(0, 10))
        
        score_label_text = tk.Label(
            score_container,
            text='分数',
            font=font.Font(family='Microsoft YaHei', size=9),
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        score_label_text.pack(anchor=tk.W)
        
        self.score_label = tk.Label(
            score_container,
            text=f'{self.game_state.score}',
            font=score_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        self.score_label.pack(anchor=tk.W)
        
        combo_container = tk.Frame(
            left_section,
            bg=GameConfig.COLORS['status_card_bg'],
            padx=15,
            pady=5
        )
        combo_container.pack(side=tk.LEFT, padx=(0, 10))
        
        combo_label_text = tk.Label(
            combo_container,
            text='连击',
            font=font.Font(family='Microsoft YaHei', size=9),
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        combo_label_text.pack(anchor=tk.W)
        
        self.combo_label = tk.Label(
            combo_container,
            text='0',
            font=score_font,
            fg=GameConfig.COLORS['combo_text'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        self.combo_label.pack(anchor=tk.W)
        
        center_section = tk.Frame(status_frame, bg=GameConfig.COLORS['status_bar_bg'])
        center_section.pack(side=tk.LEFT, padx=15, fill=tk.Y, expand=True)
        
        health_container = tk.Frame(
            center_section,
            bg=GameConfig.COLORS['status_card_bg'],
            padx=15,
            pady=5
        )
        health_container.pack(side=tk.LEFT, padx=(0, 10))
        
        health_label_text = tk.Label(
            health_container,
            text='生命',
            font=font.Font(family='Microsoft YaHei', size=9),
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        health_label_text.pack(anchor=tk.W)
        
        self.health_label = tk.Label(
            health_container,
            text='❤ ❤ ❤ ❤ ❤',
            font=level_font,
            fg=GameConfig.COLORS['health_good'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        self.health_label.pack(anchor=tk.W)
        
        level_container = tk.Frame(
            center_section,
            bg=GameConfig.COLORS['status_card_bg'],
            padx=15,
            pady=5
        )
        level_container.pack(side=tk.LEFT)
        
        level_label_text = tk.Label(
            level_container,
            text='等级',
            font=font.Font(family='Microsoft YaHei', size=9),
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        level_label_text.pack(anchor=tk.W)
        
        self.level_label = tk.Label(
            level_container,
            text=f'{self.game_state.level}',
            font=level_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        self.level_label.pack(anchor=tk.W)
        
        right_section = tk.Frame(status_frame, bg=GameConfig.COLORS['status_bar_bg'])
        right_section.pack(side=tk.RIGHT, padx=15, fill=tk.Y)
        
        difficulty_container = tk.Frame(
            right_section,
            bg=GameConfig.COLORS['status_card_bg'],
            padx=15,
            pady=5
        )
        difficulty_container.pack(side=tk.LEFT, padx=(0, 10))
        
        difficulty_label_text = tk.Label(
            difficulty_container,
            text='难度',
            font=font.Font(family='Microsoft YaHei', size=9),
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        difficulty_label_text.pack(anchor=tk.W)
        
        self.difficulty_label = tk.Label(
            difficulty_container,
            text=GameConfig.DIFFICULTY_SETTINGS[self.game_state.difficulty]['name'],
            font=level_font,
            fg=GameConfig.COLORS['text'],
            bg=GameConfig.COLORS['status_card_bg']
        )
        self.difficulty_label.pack(anchor=tk.W)
        
        self.slow_effect_label = tk.Label(
            right_section,
            text='',
            font=level_font,
            fg=GameConfig.COLORS['special_slow'],
            bg=GameConfig.COLORS['status_bar_bg']
        )
        self.slow_effect_label.pack(side=tk.LEFT)
        
        self.pause_label = tk.Label(
            right_section,
            text='',
            font=status_font,
            fg=GameConfig.COLORS['text'],
            bg=GameConfig.COLORS['status_bar_bg']
        )
        self.pause_label.pack(side=tk.RIGHT, padx=10)
        
        game_frame = tk.Frame(
            self,
            bg=GameConfig.COLORS['game_area']
        )
        game_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 2))
        
        self.game_canvas = tk.Canvas(
            game_frame,
            bg=GameConfig.COLORS['game_area'],
            highlightthickness=0
        )
        self.game_canvas.pack(fill=tk.BOTH, expand=True)
        
        self.effects_manager = EffectsManager(self.game_canvas)
        
        self._draw_background_decor()
        
        self.pause_overlay = self.game_canvas.create_rectangle(
            0, 0, 1, 1,
            fill=GameConfig.COLORS['background'],
            stipple='gray50',
            state=tk.HIDDEN
        )
        
        self.pause_text = self.game_canvas.create_text(
            1, 1,
            text='游戏暂停\n按空格键继续',
            font=('Microsoft YaHei', 24, 'bold'),
            fill=GameConfig.COLORS['text'],
            justify=tk.CENTER,
            state=tk.HIDDEN
        )
        
        input_frame = tk.Frame(
            self,
            bg=GameConfig.COLORS['input_bg'],
            height=GameConfig.INPUT_AREA_HEIGHT
        )
        input_frame.pack(fill=tk.X)
        input_frame.pack_propagate(False)
        
        input_inner = tk.Frame(input_frame, bg=GameConfig.COLORS['input_bg'])
        input_inner.pack(expand=True)
        
        input_label = tk.Label(
            input_inner,
            text='🎯',
            font=input_font,
            bg=GameConfig.COLORS['input_bg']
        )
        input_label.pack(side=tk.LEFT, padx=(10, 5))
        
        self.input_var = tk.StringVar()
        self.input_entry = tk.Entry(
            input_inner,
            textvariable=self.input_var,
            font=input_font,
            fg=GameConfig.COLORS['input_text'],
            bg=GameConfig.COLORS['highlight'],
            insertbackground=GameConfig.COLORS['word_text'],
            width=25,
            justify=tk.CENTER,
            relief=tk.FLAT,
            highlightbackground=GameConfig.COLORS['text'],
            highlightcolor=GameConfig.COLORS['text'],
            highlightthickness=2
        )
        self.input_entry.pack(side=tk.LEFT, padx=10, ipady=8)
        self.input_entry.focus_set()
        
        self.submit_button = tk.Button(
            input_inner,
            text='确认',
            font=font.Font(family='Microsoft YaHei', size=14, weight='bold'),
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['button'],
            activebackground=GameConfig.COLORS['button_hover'],
            activeforeground=GameConfig.COLORS['word_text'],
            cursor='hand2',
            width=8,
            relief=tk.FLAT,
            command=self._submit_word
        )
        self.submit_button.pack(side=tk.LEFT, padx=10, ipady=8)
        
        hint_frame = tk.Frame(input_frame, bg=GameConfig.COLORS['input_bg'])
        hint_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=(0, 5))
        
        hint_label = tk.Label(
            hint_frame,
            text='回车确认 | 空格暂停',
            font=hint_font,
            fg=GameConfig.COLORS['text_secondary'],
            bg=GameConfig.COLORS['input_bg']
        )
        hint_label.pack(side=tk.LEFT, padx=20)
        
        self.combo_multiplier_label = tk.Label(
            hint_frame,
            text='',
            font=hint_font,
            fg=GameConfig.COLORS['combo_text'],
            bg=GameConfig.COLORS['input_bg']
        )
        self.combo_multiplier_label.pack(side=tk.RIGHT, padx=20)
        
        self._update_status_display()
    
    def _draw_background_decor(self):
        self.update_idletasks()
        canvas_width = self.game_canvas.winfo_width()
        canvas_height = self.game_canvas.winfo_height()
        
        if canvas_width < 100 or canvas_height < 100:
            canvas_width = GameConfig.WINDOW_WIDTH
            canvas_height = GameConfig.GAME_AREA_HEIGHT
        
        self.game_canvas.delete('bg_decor')
        
        for x in range(0, canvas_width, 50):
            self.game_canvas.create_line(
                x, 0, x, canvas_height,
                fill=GameConfig.COLORS['grid_line'],
                tags='bg_decor'
            )
        
        for y in range(0, canvas_height, 50):
            self.game_canvas.create_line(
                0, y, canvas_width, y,
                fill=GameConfig.COLORS['grid_line'],
                tags='bg_decor'
            )
        
        danger_y = canvas_height * (1 - GameConfig.DANGER_ZONE_RATIO)
        
        self.game_canvas.create_rectangle(
            0, danger_y, canvas_width, canvas_height,
            fill=GameConfig.COLORS['highlight'],
            outline='',
            tags='bg_decor'
        )
        
        self.danger_line = self.game_canvas.create_line(
            0, danger_y, canvas_width, danger_y,
            fill=GameConfig.COLORS['danger_line'],
            width=2,
            dash=(10, 5),
            tags='bg_decor'
        )
        
        danger_label = self.game_canvas.create_text(
            60, danger_y - 15,
            text='⚠ 危险区域',
            font=('Microsoft YaHei', 10),
            fill=GameConfig.COLORS['health_danger'],
            tags='bg_decor'
        )
        
        canvas_width2 = self.game_canvas.winfo_width()
        canvas_height2 = self.game_canvas.winfo_height()
        
        if canvas_width2 > 100 and canvas_height2 > 100:
            self.game_canvas.coords(
                self.pause_overlay,
                0, 0, canvas_width2, canvas_height2
            )
            self.game_canvas.coords(
                self.pause_text,
                canvas_width2 // 2, canvas_height2 // 2
            )
    
    def _bind_events(self):
        self.input_entry.bind('<Return>', lambda event: self._submit_word())
        self.input_entry.bind('<space>', lambda event: self._toggle_pause())
        self.bind_all('<space>', lambda event: self._toggle_pause())
        self.bind('<Configure>', self._on_resize)
    
    def _on_resize(self, event):
        if self.game_canvas and self.is_running:
            self._draw_background_decor()
    
    def _start_game_loop(self):
        self.is_running = True
        self._draw_background_decor()
        self._spawn_word()
        self._game_loop()
    
    def _game_loop(self):
        if not self.is_running:
            return
        
        if not self.game_state.is_paused:
            self._update_words()
            self._draw_words()
            self.effects_manager.update()
            self._update_slow_effect_display()
            self._check_game_over()
        
        self.game_loop_id = self.after(16, self._game_loop)
    
    def _update_slow_effect_display(self):
        if self.game_state.slow_effect_active:
            self.slow_effect_label.config(text='❄ 减速中')
        else:
            self.slow_effect_label.config(text='')
    
    def _spawn_word(self):
        if not self.is_running or self.game_state.is_game_over:
            return
        
        if not self.game_state.is_paused:
            word, special_type = self.word_generator.get_word_with_special(self.game_state.level)
            
            canvas_width = self.game_canvas.winfo_width()
            if canvas_width < 100:
                canvas_width = GameConfig.WINDOW_WIDTH
            
            x = random.randint(60, canvas_width - 100)
            y = -30
            
            falling_word = FallingWord(
                word=word,
                x=x,
                y=y,
                speed=self.game_state.current_speed,
                special_type=special_type
            )
            self.falling_words.append(falling_word)
        
        self.spawn_timer_id = self.after(
            int(self.game_state.current_spawn_interval),
            self._spawn_word
        )
    
    def _update_words(self):
        canvas_height = self.game_canvas.winfo_height()
        if canvas_height < 100:
            canvas_height = GameConfig.GAME_AREA_HEIGHT
        
        for word in self.falling_words[:]:
            word.update()
            
            if word.is_out_of_bounds(canvas_height):
                self.falling_words.remove(word)
                self._word_missed()
    
    def _draw_words(self):
        self.game_canvas.delete('word')
        
        current_input = self.input_var.get().lower()
        canvas_height = self.game_canvas.winfo_height()
        if canvas_height < 100:
            canvas_height = GameConfig.GAME_AREA_HEIGHT
        
        for word in self.falling_words:
            if word.matched:
                continue
            
            matched_part, remaining_part = word.get_display_text(current_input)
            is_matching = bool(matched_part)
            danger_level = word.get_danger_level(canvas_height)
            special_info = word.get_special_info()
            
            if special_info:
                special_color = special_info['color']
                special_icon = special_info['icon']
                
                bbox_x_left = word.x - 50
                bbox_x_right = word.x + 50
                bbox_y_top = word.y - 15
                bbox_y_bottom = word.y + 15
                
                bg_color = special_color
                
                self.game_canvas.create_rectangle(
                    bbox_x_left - 10, bbox_y_top - 5,
                    bbox_x_right + 10, bbox_y_bottom + 5,
                    fill=bg_color,
                    outline=special_color,
                    width=2,
                    tags='word'
                )
                
                icon_id = self.game_canvas.create_text(
                    bbox_x_left - 20,
                    word.y,
                    text=special_icon,
                    font=('Microsoft YaHei', 20),
                    fill='#ffffff',
                    tags='word'
                )
            
            if is_matching:
                matched_font_size = 20
                matched_color = GameConfig.COLORS['word_matched']
                remaining_font_size = 20
                remaining_color = GameConfig.COLORS['word_text']
                
                if danger_level > 0:
                    remaining_color = GameConfig.COLORS['word_danger']
                
                matched_text_id = self.game_canvas.create_text(
                    word.x,
                    word.y,
                    text=matched_part,
                    font=('Microsoft YaHei', matched_font_size, 'bold'),
                    fill=matched_color,
                    tags='word'
                )
                
                bbox = self.game_canvas.bbox(matched_text_id)
                if bbox:
                    remaining_text_id = self.game_canvas.create_text(
                        bbox[2],
                        word.y,
                        text=remaining_part,
                        font=('Microsoft YaHei', remaining_font_size),
                        fill=remaining_color,
                        tags='word',
                        anchor=tk.W
                    )
            else:
                font_size = 18
                color = GameConfig.COLORS['word_text']
                
                if danger_level > 0.5:
                    font_size = 22
                    color = GameConfig.COLORS['word_danger']
                elif danger_level > 0:
                    color = GameConfig.COLORS['health_warning']
                
                if special_info:
                    color = '#ffffff'
                    font_size = 19
                
                self.game_canvas.create_text(
                    word.x,
                    word.y,
                    text=word.word,
                    font=('Microsoft YaHei', font_size, 'bold' if danger_level > 0.5 else 'normal'),
                    fill=color,
                    tags='word'
                )
    
    def _submit_word(self):
        if self.game_state.is_paused or self.game_state.is_game_over:
            return
        
        input_word = self.input_var.get().strip().lower()
        
        if not input_word:
            return
        
        matched_word = None
        for word in self.falling_words[:]:
            if word.check_match(input_word):
                matched_word = word
                break
        
        if matched_word:
            matched_word.matched = True
            self.falling_words.remove(matched_word)
            
            score_gained = self.game_state.add_score(len(input_word))
            
            special_info = matched_word.get_special_info()
            special_effect_result = None
            
            if special_info:
                special_effect_result = self._handle_special_word(
                    matched_word.special_type,
                    score_gained
                )
                if special_effect_result and 'bonus_score' in special_effect_result:
                    score_gained += special_effect_result['bonus_score']
            
            self.effects_manager.create_destroy_effect(
                matched_word.x,
                matched_word.y,
                special_info['color'] if special_info else GameConfig.COLORS['word_matched'],
                matched_word.special_type
            )
            
            self.effects_manager.create_float_text(
                matched_word.x + 40,
                matched_word.y - 20,
                f'+{score_gained}',
                GameConfig.COLORS['word_matched']
            )
            
            current_combo = self.game_state.get_current_combo()
            if current_combo >= 2:
                canvas_width = self.game_canvas.winfo_width()
                canvas_height = self.game_canvas.winfo_height()
                if canvas_width < 100:
                    canvas_width = GameConfig.WINDOW_WIDTH
                if canvas_height < 100:
                    canvas_height = GameConfig.GAME_AREA_HEIGHT
                
                combo_tier = self.game_state.combo_system.get_combo_tier()
                self.effects_manager.create_combo_display(
                    canvas_width // 2,
                    canvas_height // 3,
                    current_combo,
                    combo_tier
                )
            
            self._update_status_display()
        
        self.input_var.set('')
        self.input_entry.focus_set()
    
    def _handle_special_word(self, special_type, base_score):
        if special_type == 'bonus':
            bonus_score = base_score
            self.game_state.score += bonus_score
            return {'type': 'bonus', 'bonus_score': bonus_score, 'message': f'双倍分数! +{bonus_score}'}
        
        elif special_type == 'heal':
            if self.game_state.add_life():
                self._update_status_display()
                return {'type': 'heal', 'message': '生命值 +1!'}
            return {'type': 'heal', 'message': '生命已满!'}
        
        elif special_type == 'slow':
            self.game_state.activate_slow_effect(3000)
            return {'type': 'slow', 'message': '全场减速 3秒!'}
        
        return None
    
    def _word_missed(self):
        self.game_state.lose_life()
        self._update_status_display()
    
    def _update_status_display(self):
        self.score_label.config(text=f'{self.game_state.score}')
        self.level_label.config(text=f'{self.game_state.level}')
        
        current_combo = self.game_state.get_current_combo()
        self.combo_label.config(text=f'{current_combo}')
        
        if current_combo >= 20:
            self.combo_label.config(fg=GameConfig.COLORS['special_heal'])
        elif current_combo >= 10:
            self.combo_label.config(fg=GameConfig.COLORS['special_bonus'])
        elif current_combo >= 5:
            self.combo_label.config(fg=GameConfig.COLORS['special_slow'])
        else:
            self.combo_label.config(fg=GameConfig.COLORS['combo_text'])
        
        combo_multiplier = self.game_state.combo_system.get_multiplier()
        if combo_multiplier > 1.0:
            self.combo_multiplier_label.config(text=f'连击加成: x{combo_multiplier}')
        else:
            self.combo_multiplier_label.config(text='')
        
        hearts = ' '.join(['❤'] * self.game_state.lives)
        empty_hearts = ' '.join(['♡'] * (GameConfig.INITIAL_LIVES - self.game_state.lives))
        heart_display = hearts + (' ' + empty_hearts if empty_hearts else '')
        self.health_label.config(text=heart_display)
        
        if self.game_state.lives <= 2:
            self.health_label.config(fg=GameConfig.COLORS['health_danger'])
        elif self.game_state.lives <= 3:
            self.health_label.config(fg=GameConfig.COLORS['health_warning'])
        else:
            self.health_label.config(fg=GameConfig.COLORS['health_good'])
    
    def _toggle_pause(self):
        if self.game_state.is_game_over:
            return
        
        is_paused = self.game_state.toggle_pause()
        
        canvas_width = self.game_canvas.winfo_width()
        canvas_height = self.game_canvas.winfo_height()
        if canvas_width > 100 and canvas_height > 100:
            self.game_canvas.coords(
                self.pause_overlay,
                0, 0, canvas_width, canvas_height
            )
            self.game_canvas.coords(
                self.pause_text,
                canvas_width // 2, canvas_height // 2
            )
        
        if is_paused:
            self.pause_label.config(text='⏸ 已暂停')
            self.game_canvas.itemconfig(self.pause_overlay, state=tk.NORMAL)
            self.game_canvas.itemconfig(self.pause_text, state=tk.NORMAL)
            self.game_canvas.tag_raise(self.pause_overlay)
            self.game_canvas.tag_raise(self.pause_text)
        else:
            self.pause_label.config(text='')
            self.game_canvas.itemconfig(self.pause_overlay, state=tk.HIDDEN)
            self.game_canvas.itemconfig(self.pause_text, state=tk.HIDDEN)
        
        return 'break'
    
    def _check_game_over(self):
        if self.game_state.is_game_over:
            self._stop_game_loop()
            DataManager.set_max_score(self.game_state.score)
            self.after(500, self._end_game)
    
    def _stop_game_loop(self):
        self.is_running = False
        
        if self.game_loop_id:
            self.after_cancel(self.game_loop_id)
            self.game_loop_id = None
        
        if self.spawn_timer_id:
            self.after_cancel(self.spawn_timer_id)
            self.spawn_timer_id = None
    
    def _end_game(self):
        game_stats = self.game_state.get_game_stats()
        self.controller.end_game(
            final_score=game_stats['final_score'],
            level=game_stats['level'],
            game_stats=game_stats
        )
    
    def pack(self, **kwargs):
        super().pack(**kwargs)
        self.update_idletasks()
        self.after(100, self._start_game_loop)
    
    def destroy(self):
        self._stop_game_loop()
        if self.effects_manager:
            self.effects_manager.clear_all()
        super().destroy()
