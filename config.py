class GameConfig:
    WINDOW_WIDTH = 800
    WINDOW_HEIGHT = 600
    GAME_AREA_HEIGHT = 450
    STATUS_AREA_HEIGHT = 60
    INPUT_AREA_HEIGHT = 90
    
    INITIAL_LIVES = 5
    
    DIFFICULTY_SETTINGS = {
        'easy': {
            'name': '简单',
            'initial_speed': 1,
            'speed_increase': 0.1,
            'spawn_interval': 3000,
            'spawn_decrease': 100,
            'min_spawn_interval': 1500,
            'score_multiplier': 1.0
        },
        'normal': {
            'name': '普通',
            'initial_speed': 1.5,
            'speed_increase': 0.15,
            'spawn_interval': 2500,
            'spawn_decrease': 150,
            'min_spawn_interval': 1000,
            'score_multiplier': 1.5
        },
        'hard': {
            'name': '困难',
            'initial_speed': 2,
            'speed_increase': 0.2,
            'spawn_interval': 2000,
            'spawn_decrease': 200,
            'min_spawn_interval': 800,
            'score_multiplier': 2.0
        }
    }
    
    LEVEL_UP_SCORE = 500
    MAX_SCORE_FILE = 'max_score.json'
    
    DANGER_ZONE_RATIO = 0.15
    
    SPECIAL_WORD_CHANCE = 0.15
    SPECIAL_WORD_TYPES = {
        'bonus': {
            'name': '加分',
            'icon': '⭐',
            'color': '#fbbf24',
            'effect': 'double_score',
            'description': '双倍分数'
        },
        'heal': {
            'name': '回血',
            'icon': '❤',
            'color': '#ef4444',
            'effect': 'add_life',
            'description': '+1 生命值'
        },
        'slow': {
            'name': '减速',
            'icon': '❄',
            'color': '#60a5fa',
            'effect': 'slow_down',
            'description': '全场减速3秒'
        }
    }
    
    COMBO_TIMEOUT = 3000
    COMBO_MULTIPLIERS = {
        0: 1.0,
        5: 1.2,
        10: 1.5,
        20: 2.0,
        50: 3.0
    }
    
    EFFECTS = {
        'fade_duration': 300,
        'scale_duration': 200,
        'particle_count': 8,
        'float_text_duration': 1000,
        'float_text_distance': 50
    }
    
    COLORS = {
        'background': '#0d1117',
        'game_area': '#161b22',
        'game_area_inner': '#21262d',
        'text': '#f85149',
        'text_secondary': '#8b949e',
        'text_light': '#c9d1d9',
        'highlight': '#1f6feb',
        'highlight_hover': '#388bfd',
        'button': '#238636',
        'button_hover': '#2ea043',
        'button_active': '#29903c',
        'button_disabled': '#484f58',
        'word_text': '#ffffff',
        'word_matched': '#3fb950',
        'word_danger': '#f85149',
        'word_danger_glow': '#ff6b6b',
        'input_bg': '#161b22',
        'input_text': '#ffffff',
        'input_placeholder': '#6e7681',
        'input_border': '#30363d',
        'health_good': '#3fb950',
        'health_warning': '#d29922',
        'health_danger': '#f85149',
        'danger_zone': '#1a0f1f',
        'danger_line': '#f85149',
        'combo_text': '#d29922',
        'combo_glow': '#e3b341',
        'special_bonus': '#d29922',
        'special_heal': '#f85149',
        'special_slow': '#58a6ff',
        'status_bar_bg': '#010409',
        'status_card_bg': '#21262d',
        'card_bg': '#161b22',
        'card_border': '#30363d',
        'card_hover': '#21262d',
        'grid_line': '#21262d',
        'particle_colors': ['#3fb950', '#d29922', '#58a6ff', '#f85149', '#ffffff']
    }
