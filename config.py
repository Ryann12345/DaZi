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
        'background': '#0f0f1a',
        'game_area': '#1a1a2e',
        'game_area_inner': '#16213e',
        'text': '#e94560',
        'text_secondary': '#8892b0',
        'highlight': '#0f3460',
        'highlight_hover': '#1a4a7a',
        'button': '#e94560',
        'button_hover': '#ff6b6b',
        'word_text': '#ffffff',
        'word_matched': '#4ade80',
        'word_danger': '#ef4444',
        'word_danger_glow': '#ff6b6b',
        'input_bg': '#16213e',
        'input_text': '#ffffff',
        'input_placeholder': '#4a5568',
        'health_good': '#4ade80',
        'health_warning': '#fbbf24',
        'health_danger': '#ef4444',
        'danger_zone': 'rgba(239, 68, 68, 0.1)',
        'danger_line': '#ef4444',
        'combo_text': '#fbbf24',
        'combo_glow': '#fcd34d',
        'special_bonus': '#fbbf24',
        'special_heal': '#ef4444',
        'special_slow': '#60a5fa',
        'status_bar_bg': '#0a0a14',
        'status_card_bg': '#16213e',
        'grid_line': 'rgba(255, 255, 255, 0.03)',
        'particle_colors': ['#4ade80', '#fbbf24', '#60a5fa', '#ef4444', '#ffffff']
    }
