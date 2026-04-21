from config import GameConfig

class FallingWord:
    def __init__(self, word, x, y, speed):
        self.word = word
        self.x = x
        self.y = y
        self.speed = speed
        self.matched = False
        self.destroyed = False
    
    def update(self):
        self.y += self.speed
    
    def is_out_of_bounds(self, bottom):
        return self.y > bottom
    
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
