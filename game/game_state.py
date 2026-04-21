from config import GameConfig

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
    
    def add_score(self, word_length):
        base_score = word_length * 10
        level_bonus = self.level * 2
        difficulty_multiplier = self.settings['score_multiplier']
        
        total_score = int((base_score + level_bonus) * difficulty_multiplier)
        self.score += total_score
        self.words_cleared += 1
        
        self._update_level()
        
        return total_score
    
    def _update_level(self):
        new_level = (self.score // GameConfig.LEVEL_UP_SCORE) + 1
        if new_level > self.level:
            self.level = new_level
            self._increase_difficulty()
    
    def _increase_difficulty(self):
        speed_increase = self.settings['speed_increase'] * (self.level - 1)
        self.current_speed = self.settings['initial_speed'] + speed_increase
        
        spawn_decrease = self.settings['spawn_decrease'] * (self.level - 1)
        self.current_spawn_interval = max(
            self.settings['min_spawn_interval'],
            self.settings['spawn_interval'] - spawn_decrease
        )
    
    def lose_life(self):
        if self.lives > 0:
            self.lives -= 1
            if self.lives <= 0:
                self.is_game_over = True
            return True
        return False
    
    def pause(self):
        self.is_paused = True
    
    def resume(self):
        self.is_paused = False
    
    def toggle_pause(self):
        self.is_paused = not self.is_paused
        return self.is_paused
    
    def reset(self):
        self.score = 0
        self.level = 1
        self.lives = GameConfig.INITIAL_LIVES
        self.is_paused = False
        self.is_game_over = False
        self.current_speed = self.settings['initial_speed']
        self.current_spawn_interval = self.settings['spawn_interval']
        self.words_cleared = 0
