import random
from .words import WORD_LIST
from .special_word import SpecialWord

class WordGenerator:
    def __init__(self):
        self.word_list = WORD_LIST
    
    def get_random_word(self, level=1):
        difficulty_bonus = min(level - 1, 10)
        min_length = max(3, 3 + difficulty_bonus // 3)
        max_length = min(8, 5 + difficulty_bonus // 2)
        
        suitable_words = [
            word for word in self.word_list
            if min_length <= len(word) <= max_length
        ]
        
        if not suitable_words:
            suitable_words = self.word_list
        
        return random.choice(suitable_words).lower()
    
    def get_word_with_special(self, level=1):
        word = self.get_random_word(level)
        special_type = SpecialWord.get_random_type()
        return word, special_type
