from config import GameConfig

class ComboSystem:
    def __init__(self):
        self.current_combo = 0
        self.max_combo = 0
        self.last_hit_time = 0
        self.is_active = False
    
    def add_combo(self, current_time=None):
        self.current_combo += 1
        self.is_active = True
        if current_time:
            self.last_hit_time = current_time
        if self.current_combo > self.max_combo:
            self.max_combo = self.current_combo
        return self.current_combo
    
    def reset_combo(self):
        self.current_combo = 0
        self.is_active = False
    
    def get_multiplier(self):
        multipliers = GameConfig.COMBO_MULTIPLIERS
        sorted_thresholds = sorted(multipliers.keys(), reverse=True)
        
        for threshold in sorted_thresholds:
            if self.current_combo >= threshold:
                return multipliers[threshold]
        
        return multipliers[0]
    
    def is_combo_active(self):
        return self.current_combo > 0
    
    def get_combo_tier(self):
        if self.current_combo >= 50:
            return 'legendary'
        elif self.current_combo >= 20:
            return 'master'
        elif self.current_combo >= 10:
            return 'expert'
        elif self.current_combo >= 5:
            return 'good'
        else:
            return 'none'
    
    def should_show_combo(self):
        return self.current_combo >= 2
    
    def get_combo_text(self):
        if self.current_combo >= 50:
            return f'{self.current_combo} 连击! 超神!'
        elif self.current_combo >= 20:
            return f'{self.current_combo} 连击! 大师!'
        elif self.current_combo >= 10:
            return f'{self.current_combo} 连击! 厉害!'
        elif self.current_combo >= 5:
            return f'{self.current_combo} 连击! 不错!'
        elif self.current_combo >= 2:
            return f'{self.current_combo} 连击!'
        return ''
    
    def reset(self):
        self.current_combo = 0
        self.max_combo = 0
        self.last_hit_time = 0
        self.is_active = False
