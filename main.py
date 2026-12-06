import pygame
import random
import math

# Pygame initialize karein
pygame.init()

# Screen settings
WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Diwali & Happy New Year Fireworks")
clock = pygame.time.Clock()

# Colors
BLACK = (10, 10, 18)
WHITE = (255, 255, 255)
COLORS = [
    (255, 50, 80),    # Red/Pink
    (50, 255, 120),   # Neon Green
    (80, 180, 255),   # Sky Blue
    (255, 220, 50),   # Golden Yellow
    (220, 80, 255),   # Purple
    (255, 140, 40),   # Orange
    (255, 255, 255)   # Sparkle White
]

# Font setup
font = pygame.font.SysFont("Arial", 42, bold=True)


class Particle:
    def __init__(self, x, y, color, vx, vy, life, size=2.5):
        self.x = x
        self.y = y
        self.color = color
        self.vx = vx
        self.vy = vy
        self.ay = 0.05  # Gravity (image ke ay: 0.04 jaisa effect)
        self.life = life
        self.max_life = life
        self.size = size

    def update(self):
        self.vx *= 0.98  # Air resistance
        self.vy += self.ay
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

    def draw(self, surface):
        if self.life > 0:
            # Fade out effect jaise particle purana hota hai
            alpha_ratio = self.life / self.max_life
            current_color = (
                int(self.color[0] * alpha_ratio),
                int(self.color[1] * alpha_ratio),
                int(self.color[2] * alpha_ratio)
            )
            pygame.draw.circle(surface, current_color, (int(self.x), int(self.y)), int(self.size))


class Rocket:
    def __init__(self, target_x=None, target_y=None):
        self.x = target_x if target_x else random.randint(150, WIDTH - 150)
        self.y = HEIGHT
        self.target_y = target_y if target_y else random.randint(140, 320)
        self.vy = random.uniform(-11, -8.5)
        self.color = random.choice(COLORS)
        self.exploded = False
        self.trail = []

    def update(self):
        if not self.exploded:
            self.trail.append((self.x, self.y))
            if len(self.trail) > 8:
                self.trail.pop(0)

            self.y += self.vy
            self.vy += 0.12  # Upar jate waqt speed thodi kam hogi

            if self.y <= self.target_y or self.vy >= 0:
                self.exploded = True
                return self.explode()
        return []

    def explode(self):
        particles = []
        color = self.color
        burst_type = random.choice(["circle", "double_ring", "flower"])
        max_particles = random.randint(55, 85)
        base_velocity = random.uniform(3.5, 6.5)

        for i in range(max_particles):
            rad = (i * math.pi * 2) / max_particles
            
            if burst_type == "circle":
                speed = base_velocity + random.uniform(-0.8, 0.8)
            elif burst_type == "double_ring":
                speed = base_velocity if i % 2 == 0 else base_velocity * 0.55
            else:  # flower pattern
                speed = base_velocity * (0.7 + 0.4 * math.sin(rad * 6))

            vx = math.cos(rad) * speed + random.uniform(-0.4, 0.4)
            vy = math.sin(rad) * speed + random.uniform(-0.4, 0.4)
            life = random.randint(55, 95)
            size = random.uniform(2.0, 3.5)

            particles.append(Particle(self.x, self.y, color, vx, vy, life, size))

        return particles

    def draw(self, surface):
        if not self.exploded:
            # Rocket trail draw karein
            for idx, pos in enumerate(self.trail):
                radius = max(1, idx // 2)
                pygame.draw.circle(surface, self.color, (int(pos[0]), int(pos[1])), radius)
            pygame.draw.circle(surface, WHITE, (int(self.x), int(self.y)), 3)


def main():
    rockets = []
    particles = []
    running = True

    # Trail blur effect ke liye semi-transparent surface
    fade_surface = pygame.Surface((WIDTH, HEIGHT))
    fade_surface.fill(BLACK)
    fade_surface.set_alpha(45)

    while running:
        clock.tick(60)  # 60 FPS

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # Mouse click karne par wahan rocket launch hoga
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                rockets.append(Rocket(target_x=mx, target_y=my))

        # Background fade (is se motion trail effect aata hai)
        screen.blit(fade_surface, (0, 0))

        # Title Text (Image jaisa)
        title_text = font.render("Happy Diwali & New Year Fireworks", True, WHITE)
        text_rect = title_text.get_rect(center=(WIDTH // 2, 70))
        screen.blit(title_text, text_rect)

        # Randomly naye rockets launch karein
        if random.random() < 0.045:
            rockets.append(Rocket())

        # Rockets update aur draw karein
        for rocket in rockets[:]:
            new_particles = rocket.update()
            if new_particles:
                particles.extend(new_particles)
            if rocket.exploded:
                rockets.remove(rocket)
            else:
                rocket.draw(screen)

        # Particles update aur draw karein
        for p in particles[:]:
            p.update()
            if p.life <= 0:
                particles.remove(p)
            else:
                p.draw(screen)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()