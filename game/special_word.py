import random
from config import GameConfig

class SpecialWord:
    TYPES = GameConfig.SPECIAL_WORD_TYPES
    CHANCE = GameConfig.SPECIAL_WORD_CHANCE
    
    @classmethod
    def get_random_type(cls):
        if random.random() > cls.CHANCE:
            return None
        
        types = list(cls.TYPES.keys())
        return random.choice(types)
    
    @classmethod
    def get_type_info(cls, special_type):
        if special_type and special_type in cls.TYPES:
            return cls.TYPES[special_type]
        return None
    
    @classmethod
    def apply_effect(cls, special_type, game_state, score_gained=None):
        if not special_type or special_type not in cls.TYPES:
            return None
        
        effect_type = cls.TYPES[special_type]['effect']
        result = {'type': special_type, 'effect': effect_type, 'message': ''}
        
        if effect_type == 'double_score':
            if score_gained:
                bonus_score = score_gained
                game_state.score += bonus_score
                result['bonus_score'] = bonus_score
                result['message'] = f'双倍分数! +{bonus_score}'
        
        elif effect_type == 'add_life':
            if game_state.lives < GameConfig.INITIAL_LIVES + 3:
                game_state.lives += 1
                result['lives_gained'] = 1
                result['message'] = '生命值 +1!'
        
        elif effect_type == 'slow_down':
            result['slow_duration'] = 3000
            result['message'] = '全场减速 3秒!'
        
        return result
