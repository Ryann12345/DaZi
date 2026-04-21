import tkinter as tk
from tkinter import font
import random
from config import GameConfig
from game import GameState, WordGenerator, FallingWord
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
        
        self._create_widgets()
        self._bind_events()
    
    def _create_widgets(self):
        status_font = font.Font(family='Arial', size=12, weight='bold')
        input_font = font.Font(family='Arial', size=16)
        
        status_frame = tk.Frame(self, bg=GameConfig.COLORS['highlight'], height=50)
        status_frame.pack(fill=tk.X, pady=(0, 5))
        status_frame.pack_propagate(False)
        
        self.score_label = tk.Label(
            status_frame,
            text=f'分数: {self.game_state.score}',
            font=status_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['highlight']
        )
        self.score_label.pack(side=tk.LEFT, padx=20)
        
        self.level_label = tk.Label(
            status_frame,
            text=f'等级: {self.game_state.level}',
            font=status_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['highlight']
        )
        self.level_label.pack(side=tk.LEFT, padx=20)
        
        self.health_label = tk.Label(
            status_frame,
            text=f'生命: {"❤" * self.game_state.lives}',
            font=status_font,
            fg=GameConfig.COLORS['health_good'],
            bg=GameConfig.COLORS['highlight']
        )
        self.health_label.pack(side=tk.LEFT, padx=20)
        
        self.difficulty_label = tk.Label(
            status_frame,
            text=f'难度: {GameConfig.DIFFICULTY_SETTINGS[self.game_state.difficulty]["name"]}',
            font=status_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['highlight']
        )
        self.difficulty_label.pack(side=tk.LEFT, padx=20)
        
        self.pause_label = tk.Label(
            status_frame,
            text='',
            font=status_font,
            fg=GameConfig.COLORS['text'],
            bg=GameConfig.COLORS['highlight']
        )
        self.pause_label.pack(side=tk.RIGHT, padx=20)
        
        game_frame = tk.Frame(
            self,
            bg=GameConfig.COLORS['game_area'],
            width=GameConfig.WINDOW_WIDTH,
            height=GameConfig.GAME_AREA_HEIGHT
        )
        game_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 5))
        game_frame.pack_propagate(False)
        
        self.game_canvas = tk.Canvas(
            game_frame,
            bg=GameConfig.COLORS['game_area'],
            highlightthickness=0,
            width=GameConfig.WINDOW_WIDTH,
            height=GameConfig.GAME_AREA_HEIGHT
        )
        self.game_canvas.pack(fill=tk.BOTH, expand=True)
        
        self.pause_overlay = self.game_canvas.create_rectangle(
            0, 0, GameConfig.WINDOW_WIDTH, GameConfig.GAME_AREA_HEIGHT,
            fill=GameConfig.COLORS['background'],
            stipple='gray50',
            state=tk.HIDDEN
        )
        
        self.pause_text = self.game_canvas.create_text(
            GameConfig.WINDOW_WIDTH // 2,
            GameConfig.GAME_AREA_HEIGHT // 2,
            text='游戏暂停\n按空格键继续',
            font=('Arial', 24, 'bold'),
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
        
        input_label = tk.Label(
            input_frame,
            text='输入单词:',
            font=status_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['input_bg']
        )
        input_label.pack(side=tk.LEFT, padx=20, pady=10)
        
        self.input_var = tk.StringVar()
        self.input_entry = tk.Entry(
            input_frame,
            textvariable=self.input_var,
            font=input_font,
            fg=GameConfig.COLORS['input_text'],
            bg=GameConfig.COLORS['highlight'],
            insertbackground=GameConfig.COLORS['word_text'],
            width=30,
            justify=tk.CENTER,
            relief=tk.FLAT
        )
        self.input_entry.pack(side=tk.LEFT, padx=10, pady=10)
        self.input_entry.focus_set()
        
        self.submit_button = tk.Button(
            input_frame,
            text='确认',
            font=status_font,
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['button'],
            activebackground=GameConfig.COLORS['button_hover'],
            activeforeground=GameConfig.COLORS['word_text'],
            cursor='hand2',
            width=8,
            command=self._submit_word
        )
        self.submit_button.pack(side=tk.LEFT, padx=10, pady=10)
        
        hint_label = tk.Label(
            input_frame,
            text='按回车确认 | 空格暂停',
            font=('Arial', 10),
            fg=GameConfig.COLORS['word_text'],
            bg=GameConfig.COLORS['input_bg']
        )
        hint_label.pack(side=tk.RIGHT, padx=20, pady=10)
    
    def _bind_events(self):
        self.input_entry.bind('<Return>', lambda event: self._submit_word())
        self.input_entry.bind('<space>', lambda event: self._toggle_pause())
        self.bind_all('<space>', lambda event: self._toggle_pause())
    
    def _start_game_loop(self):
        self.is_running = True
        self._spawn_word()
        self._game_loop()
    
    def _game_loop(self):
        if not self.is_running:
            return
        
        if not self.game_state.is_paused:
            self._update_words()
            self._draw_words()
            self._check_game_over()
        
        self.game_loop_id = self.after(16, self._game_loop)
    
    def _spawn_word(self):
        if not self.is_running or self.game_state.is_game_over:
            return
        
        if not self.game_state.is_paused:
            word = self.word_generator.get_random_word(self.game_state.level)
            x = random.randint(50, GameConfig.WINDOW_WIDTH - 150)
            y = -30
            
            falling_word = FallingWord(
                word=word,
                x=x,
                y=y,
                speed=self.game_state.current_speed
            )
            self.falling_words.append(falling_word)
        
        self.spawn_timer_id = self.after(
            int(self.game_state.current_spawn_interval),
            self._spawn_word
        )
    
    def _update_words(self):
        for word in self.falling_words[:]:
            word.update()
            
            if word.is_out_of_bounds(GameConfig.GAME_AREA_HEIGHT):
                self.falling_words.remove(word)
                self._word_missed()
    
    def _draw_words(self):
        self.game_canvas.delete('word')
        
        current_input = self.input_var.get().lower()
        
        for word in self.falling_words:
            if word.matched:
                continue
            
            matched_part, remaining_part = word.get_display_text(current_input)
            
            if matched_part:
                matched_text_id = self.game_canvas.create_text(
                    word.x,
                    word.y,
                    text=matched_part,
                    font=('Arial', 18, 'bold'),
                    fill=GameConfig.COLORS['health_good'],
                    tags='word'
                )
                
                bbox = self.game_canvas.bbox(matched_text_id)
                if bbox:
                    remaining_text_id = self.game_canvas.create_text(
                        bbox[2],
                        word.y,
                        text=remaining_part,
                        font=('Arial', 18),
                        fill=GameConfig.COLORS['word_text'],
                        tags='word',
                        anchor=tk.W
                    )
            else:
                self.game_canvas.create_text(
                    word.x,
                    word.y,
                    text=word.word,
                    font=('Arial', 18),
                    fill=GameConfig.COLORS['word_text'],
                    tags='word'
                )
    
    def _submit_word(self):
        if self.game_state.is_paused or self.game_state.is_game_over:
            return
        
        input_word = self.input_var.get().strip().lower()
        
        if not input_word:
            return
        
        for word in self.falling_words[:]:
            if word.check_match(input_word):
                word.matched = True
                self.falling_words.remove(word)
                score_gained = self.game_state.add_score(len(input_word))
                self._update_status_display()
                break
        
        self.input_var.set('')
        self.input_entry.focus_set()
    
    def _word_missed(self):
        self.game_state.lose_life()
        self._update_status_display()
    
    def _update_status_display(self):
        self.score_label.config(text=f'分数: {self.game_state.score}')
        self.level_label.config(text=f'等级: {self.game_state.level}')
        
        hearts = '❤' * self.game_state.lives
        self.health_label.config(text=f'生命: {hearts}')
        
        if self.game_state.lives <= 2:
            self.health_label.config(fg=GameConfig.COLORS['health_danger'])
        elif self.game_state.lives <= 3:
            self.health_label.config(fg=GameConfig.COLORS['health_warning'])
    
    def _toggle_pause(self):
        if self.game_state.is_game_over:
            return
        
        is_paused = self.game_state.toggle_pause()
        
        if is_paused:
            self.pause_label.config(text='已暂停')
            self.game_canvas.itemconfig(self.pause_overlay, state=tk.NORMAL)
            self.game_canvas.itemconfig(self.pause_text, state=tk.NORMAL)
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
        self.controller.end_game(
            final_score=self.game_state.score,
            level=self.game_state.level
        )
    
    def pack(self, **kwargs):
        super().pack(**kwargs)
        self.after(100, self._start_game_loop)
    
    def destroy(self):
        self._stop_game_loop()
        super().destroy()
