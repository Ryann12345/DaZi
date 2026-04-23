from config import GameConfig
from game.combo_system import ComboSystem

class GameState:
    def __init__(self, difficulty='normal'):
        self.difficulty = difficulty
        self.settings = GameConfig.DIFFICULTY_SETTINGS[difficulty]
        
        self.score = 0
        self.level = 1
        self.lives = GameConfig.INITIAL_LIVES
        self.is_paused = False
        self.is_game_over = False
        
        self.current_speed = self.settings['initial_speed']
        self.current_spawn_interval = self.settings['spawn_interval']
        self.words_cleared = 0
        self.words_missed = 0
        
        self.combo_system = ComboSystem()
        self.base_speed = self.settings['initial_speed']
        self.slow_effect_active = False
        self.slow_effect_timer = None
    
    def add_score(self, word_length, is_special=False, special_type=None):
        base_score = word_length * 10
        level_bonus = self.level * 2
        difficulty_multiplier = self.settings['score_multiplier']
        combo_multiplier = self.combo_system.get_multiplier()
        
        total_score = int((base_score + level_bonus) * difficulty_multiplier * combo_multiplier)
        self.score += total_score
        self.words_cleared += 1
        
        self.combo_system.add_combo()
        
        self._update_level()
        
        return total_score
    
    def _update_level(self):
        new_level = (self.score // GameConfig.LEVEL_UP_SCORE) + 1
        if new_level > self.level:
            self.level = new_level
            self._increase_difficulty()
    
    def _increase_difficulty(self):
        if not self.slow_effect_active:
            speed_increase = self.settings['speed_increase'] * (self.level - 1)
            self.current_speed = self.settings['initial_speed'] + speed_increase
            self.base_speed = self.current_speed
        
        spawn_decrease = self.settings['spawn_decrease'] * (self.level - 1)
        self.current_spawn_interval = max(
            self.settings['min_spawn_interval'],
            self.settings['spawn_interval'] - spawn_decrease
        )
    
    def lose_life(self):
        if self.lives > 0:
            self.lives -= 1
            self.words_missed += 1
            self.combo_system.reset_combo()
            
            if self.lives <= 0:
                self.is_game_over = True
            return True
        return False
    
    def activate_slow_effect(self, duration_ms=3000):
        self.slow_effect_active = True
        self.base_speed = self.current_speed
        self.current_speed = self.current_speed * 0.5
        
        if self.slow_effect_timer:
            try:
                self.slow_effect_timer.cancel()
            except:
                pass
        
        import threading
        self.slow_effect_timer = threading.Timer(duration_ms / 1000.0, self._deactivate_slow_effect)
        self.slow_effect_timer.start()
    
    def _deactivate_slow_effect(self):
        self.slow_effect_active = False
        speed_increase = self.settings['speed_increase'] * (self.level - 1)
        self.current_speed = self.settings['initial_speed'] + speed_increase
    
    def add_life(self):
        max_lives = GameConfig.INITIAL_LIVES + 3
        if self.lives < max_lives:
            self.lives += 1
            return True
        return False
    
    def get_max_combo(self):
        return self.combo_system.max_combo
    
    def get_current_combo(self):
        return self.combo_system.current_combo
    
    def get_accuracy(self):
        total = self.words_cleared + self.words_missed
        if total == 0:
            return 0.0
        return self.words_cleared / total
    
    def pause(self):
        self.is_paused = True
    
    def resume(self):
        self.is_paused = False
    
    def toggle_pause(self):
        self.is_paused = not self.is_paused
        return self.is_paused
    
    def get_game_stats(self):
        return {
            'final_score': self.score,
            'level': self.level,
            'words_cleared': self.words_cleared,
            'words_missed': self.words_missed,
            'max_combo': self.combo_system.max_combo,
            'accuracy': self.get_accuracy(),
            'difficulty': self.difficulty
        }
    
    def reset(self):
        self.score = 0
        self.level = 1
        self.lives = GameConfig.INITIAL_LIVES
        self.is_paused = False
        self.is_game_over = False
        self.current_speed = self.settings['initial_speed']
        self.current_spawn_interval = self.settings['spawn_interval']
        self.base_speed = self.settings['initial_speed']
        self.words_cleared = 0
        self.words_missed = 0
        self.combo_system.reset()
        self.slow_effect_active = False
        if self.slow_effect_timer:
            try:
                self.slow_effect_timer.cancel()
            except:
                pass
            self.slow_effect_timer = None
