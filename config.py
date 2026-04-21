class GameConfig:
    WINDOW_WIDTH = 800
    WINDOW_HEIGHT = 600
    GAME_AREA_HEIGHT = 500
    INPUT_AREA_HEIGHT = 100
    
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
    
    COLORS = {
        'background': '#1a1a2e',
        'game_area': '#16213e',
        'text': '#e94560',
        'highlight': '#0f3460',
        'button': '#e94560',
        'button_hover': '#ff6b6b',
        'word_text': '#ffffff',
        'input_bg': '#0f3460',
        'input_text': '#ffffff',
        'health_good': '#4ade80',
        'health_warning': '#fbbf24',
        'health_danger': '#ef4444'
    }
