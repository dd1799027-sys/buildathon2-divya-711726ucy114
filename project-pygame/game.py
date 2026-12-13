import pygame
import random
import sys

pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Star Catcher")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 72)

# Colors
BLACK = (10, 10, 30)
WHITE = (255, 255, 255)
YELLOW = (255, 220, 0)
BROWN = (160, 100, 40)
RED = (255, 60, 60)


class Basket:
    def __init__(self):
        self.width = 100
        self.height = 30
        self.x = WIDTH // 2 - self.width // 2
        self.y = HEIGHT - 60
        self.speed = 8

    def move(self, keys):
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < WIDTH - self.width:
            self.x += self.speed

    def draw(self):
        pygame.draw.rect(screen, BROWN, (self.x, self.y, self.width, self.height), border_radius=8)

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)


class Star:
    def __init__(self, speed):
        self.size = 20
        self.x = random.randint(self.size, WIDTH - self.size)
        self.y = -self.size
        self.speed = speed

    def fall(self):
        self.y += self.speed

    def draw(self):
        pygame.draw.circle(screen, YELLOW, (self.x, int(self.y)), self.size // 2)

    def rect(self):
        return pygame.Rect(self.x - self.size // 2, self.y - self.size // 2, self.size, self.size)


def draw_text(text, fnt, color, x, y, center=False):
    img = fnt.render(text, True, color)
    pos = img.get_rect(center=(x, y)) if center else (x, y)
    screen.blit(img, pos)


def main():
    basket = Basket()
    stars = []
    score = 0
    lives = 3
    star_speed = 4
    spawn_timer = 0
    game_over = False

    while True:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and game_over:
                if event.key == pygame.K_r:
                    return main()  # restart

        screen.fill(BLACK)

        if not game_over:
            keys = pygame.key.get_pressed()
            basket.move(keys)

            # Spawn stars
            spawn_timer += 1
            if spawn_timer >= 40:
                stars.append(Star(star_speed))
                spawn_timer = 0

            # Update stars
            for star in stars[:]:
                star.fall()
                if star.rect().colliderect(basket.rect()):
                    stars.remove(star)
                    score += 1
                    # Increase difficulty every 5 points
                    if score % 5 == 0:
                        star_speed += 0.5
                elif star.y > HEIGHT:
                    stars.remove(star)
                    lives -= 1
                    if lives <= 0:
                        game_over = True

            basket.draw()
            for star in stars:
                star.draw()

            draw_text(f"Score: {score}", font, WHITE, 10, 10)
            draw_text(f"Lives: {lives}", font, RED, WIDTH - 120, 10)
        else:
            draw_text("GAME OVER", big_font, RED, WIDTH // 2, HEIGHT // 2 - 40, center=True)
            draw_text(f"Final Score: {score}", font, WHITE, WIDTH // 2, HEIGHT // 2 + 20, center=True)
            draw_text("Press R to restart", font, WHITE, WIDTH // 2, HEIGHT // 2 + 70, center=True)

        pygame.display.flip()


main()