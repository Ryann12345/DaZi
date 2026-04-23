import random
import math
from config import GameConfig

class EffectsManager:
    def __init__(self, canvas):
        self.canvas = canvas
        self.active_effects = []
        self.particles = []
        self.float_texts = []
    
    def create_destroy_effect(self, x, y, color=None, special_type=None):
        self._create_scale_fade_effect(x, y, special_type)
        self._create_particles(x, y, color)
    
    def _create_scale_fade_effect(self, x, y, special_type=None):
        scale_duration = GameConfig.EFFECTS['scale_duration']
        fade_duration = GameConfig.EFFECTS['fade_duration']
        
        if special_type and special_type in GameConfig.SPECIAL_WORD_TYPES:
            info = GameConfig.SPECIAL_WORD_TYPES[special_type]
            icon = info['icon']
            color = info['color']
            
            text_id = self.canvas.create_text(
                x, y,
                text=icon,
                font=('Arial', 36, 'bold'),
                fill=color
            )
        else:
            text_id = self.canvas.create_text(
                x, y,
                text='✓',
                font=('Arial', 32, 'bold'),
                fill=GameConfig.COLORS['word_matched']
            )
        
        def animate_scale(step=0, max_steps=10):
            if step >= max_steps:
                self.canvas.delete(text_id)
                return
            
            scale = 1.0 + step * 0.15
            alpha = 1.0 - step / max_steps
            
            current_font_size = int(32 * scale)
            if special_type:
                current_font_size = int(36 * scale)
            
            self.canvas.itemconfig(text_id, font=('Arial', current_font_size, 'bold'))
            self.canvas.update_idletasks()
            
            self.canvas.after(scale_duration // max_steps, lambda: animate_scale(step + 1, max_steps))
        
        animate_scale()
    
    def _create_particles(self, x, y, base_color=None):
        particle_count = GameConfig.EFFECTS['particle_count']
        colors = GameConfig.COLORS['particle_colors']
        
        if base_color:
            colors = [base_color] + colors
        
        for _ in range(particle_count):
            angle = random.uniform(0, 360)
            speed = random.uniform(2, 6)
            size = random.randint(3, 8)
            color = random.choice(colors)
            
            rad_angle = math.radians(angle)
            particle = {
                'x': x,
                'y': y,
                'vx': speed * math.cos(rad_angle),
                'vy': speed * math.sin(rad_angle),
                'size': size,
                'color': color,
                'life': 1.0,
                'decay': random.uniform(0.03, 0.06)
            }
            
            particle['id'] = self.canvas.create_oval(
                x - size, y - size,
                x + size, y + size,
                fill=color,
                outline=''
            )
            self.particles.append(particle)
    
    def create_float_text(self, x, y, text, color=None, duration=None):
        if color is None:
            color = GameConfig.COLORS['word_matched']
        if duration is None:
            duration = GameConfig.EFFECTS['float_text_duration']
        
        distance = GameConfig.EFFECTS['float_text_distance']
        
        text_id = self.canvas.create_text(
            x, y,
            text=text,
            font=('Arial', 16, 'bold'),
            fill=color
        )
        
        float_text = {
            'id': text_id,
            'start_y': y,
            'target_y': y - distance,
            'life': 1.0,
            'decay': 1.0 / (duration / 16)
        }
        self.float_texts.append(float_text)
    
    def create_combo_display(self, x, y, combo_count, tier=None):
        colors = {
            'legendary': '#fbbf24',
            'master': '#ef4444',
            'expert': '#60a5fa',
            'good': '#4ade80',
            'none': '#ffffff'
        }
        
        texts = {
            'legendary': '超神!',
            'master': '大师!',
            'expert': '厉害!',
            'good': '不错!',
            'none': '连击!'
        }
        
        color = colors.get(tier, colors['none'])
        suffix = texts.get(tier, texts['none'])
        
        main_text = f'{combo_count} 连击'
        if tier and tier != 'none':
            main_text = f'{combo_count} {suffix}'
        
        text_id = self.canvas.create_text(
            x, y,
            text=main_text,
            font=('Arial', 28, 'bold'),
            fill=color
        )
        
        float_text = {
            'id': text_id,
            'start_y': y,
            'target_y': y - 80,
            'life': 1.0,
            'decay': 1.0 / 60
        }
        self.float_texts.append(float_text)
    
    def update(self):
        for particle in self.particles[:]:
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['vy'] += 0.2
            particle['life'] -= particle['decay']
            
            if particle['life'] <= 0:
                self.canvas.delete(particle['id'])
                self.particles.remove(particle)
            else:
                self.canvas.coords(
                    particle['id'],
                    particle['x'] - particle['size'] * particle['life'],
                    particle['y'] - particle['size'] * particle['life'],
                    particle['x'] + particle['size'] * particle['life'],
                    particle['y'] + particle['size'] * particle['life']
                )
        
        for float_text in self.float_texts[:]:
            float_text['life'] -= float_text['decay']
            
            if float_text['life'] <= 0:
                self.canvas.delete(float_text['id'])
                self.float_texts.remove(float_text)
            else:
                progress = 1.0 - float_text['life']
                current_y = float_text['start_y'] + (float_text['target_y'] - float_text['start_y']) * progress
                self.canvas.coords(float_text['id'], self.canvas.coords(float_text['id'])[0], current_y)
    
    def clear_all(self):
        for particle in self.particles:
            self.canvas.delete(particle['id'])
        self.particles.clear()
        
        for float_text in self.float_texts:
            self.canvas.delete(float_text['id'])
        self.float_texts.clear()
