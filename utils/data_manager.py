import json
import os
from config import GameConfig

class DataManager:
    @staticmethod
    def get_max_score():
        if not os.path.exists(GameConfig.MAX_SCORE_FILE):
            return 0
        
        try:
            with open(GameConfig.MAX_SCORE_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('max_score', 0)
        except (json.JSONDecodeError, KeyError):
            return 0
    
    @staticmethod
    def set_max_score(score):
        current_max = DataManager.get_max_score()
        if score > current_max:
            try:
                with open(GameConfig.MAX_SCORE_FILE, 'w', encoding='utf-8') as f:
                    json.dump({'max_score': score}, f, ensure_ascii=False, indent=2)
                return True
            except Exception:
                return False
        return False
    
    @staticmethod
    def is_new_record(score):
        return score > DataManager.get_max_score()
