from config import GameConfig

class FallingWord:
    def __init__(self, word, x, y, speed, special_type=None):
        self.word = word
        self.x = x
        self.y = y
        self.speed = speed
        self.special_type = special_type
        self.matched = False
        self.destroyed = False
        self.is_matching = False
        self._danger_threshold = None
    
    def update(self):
        self.y += self.speed
    
    def is_out_of_bounds(self, bottom):
        return self.y > bottom
    
    def is_in_danger_zone(self, bottom):
        if self._danger_threshold is None:
            self._danger_threshold = bottom * (1 - GameConfig.DANGER_ZONE_RATIO)
        return self.y >= self._danger_threshold
    
    def get_danger_level(self, bottom):
        if self._danger_threshold is None:
            self._danger_threshold = bottom * (1 - GameConfig.DANGER_ZONE_RATIO)
        
        if self.y < self._danger_threshold:
            return 0
        
        progress = (self.y - self._danger_threshold) / (bottom - self._danger_threshold)
        return min(1.0, max(0.0, progress))
    
    def check_match(self, input_text):
        return self.word.lower() == input_text.lower()
    
    def check_partial_match(self, input_text):
        return self.word.lower().startswith(input_text.lower())
    
    def get_display_text(self, input_text=''):
        if input_text and self.check_partial_match(input_text):
            matched_part = self.word[:len(input_text)]
            remaining_part = self.word[len(input_text):]
            return matched_part, remaining_part
        return '', self.word
    
    def get_special_info(self):
        if self.special_type and self.special_type in GameConfig.SPECIAL_WORD_TYPES:
            return GameConfig.SPECIAL_WORD_TYPES[self.special_type]
        return None
