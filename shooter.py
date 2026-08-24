import random
import pygame


WIDTH, HEIGHT = 800, 600
FPS = 60

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 30)
big_font = pygame.font.Font(None, 64)

player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 70, 50, 35)
enemy = pygame.Rect(WIDTH // 2 - 25, 50, 50, 35)
player_bullets = []
enemy_bullets = []
stars = [(random.randrange(WIDTH), random.randrange(HEIGHT)) for _ in range(70)]

score = 0
lives = 3
enemy_speed = 4
enemy_shot_timer = 0
game_over = False


def reset_game():
	global score, lives, enemy_speed, enemy_shot_timer, game_over
	player.centerx = WIDTH // 2
	enemy.centerx = WIDTH // 2
	player_bullets.clear()
	enemy_bullets.clear()
	score = 0
	lives = 3
	enemy_speed = 4
	enemy_shot_timer = 0
	game_over = False


def draw_ship(rect, color, enemy_ship=False):
	if enemy_ship:
		points = [(rect.centerx, rect.bottom), (rect.left, rect.top), (rect.centerx, rect.top + 12), (rect.right, rect.top)]
	else:
		points = [(rect.centerx, rect.top), (rect.left, rect.bottom), (rect.centerx, rect.bottom - 12), (rect.right, rect.bottom)]
	pygame.draw.polygon(screen, color, points)
	pygame.draw.polygon(screen, "white", points, 2)


running = True
while running:
	delta_time = clock.tick(FPS) / 1000
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
		if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
			reset_game()

	if not game_over:
		keys = pygame.key.get_pressed()
		if keys[pygame.K_LEFT] or keys[pygame.K_a]:
			player.x -= round(350 * delta_time)
		if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
			player.x += round(350 * delta_time)
		player.x = max(0, min(WIDTH - player.width, player.x))

		if keys[pygame.K_SPACE] and len(player_bullets) < 5:
			player_bullets.append(pygame.Rect(player.centerx - 3, player.top - 12, 6, 14))

		enemy.x += enemy_speed
		if enemy.left <= 0 or enemy.right >= WIDTH:
			enemy_speed *= -1

		enemy_shot_timer += delta_time
		if enemy_shot_timer > 1 and len(enemy_bullets) < 3:
			enemy_bullets.append(pygame.Rect(enemy.centerx - 3, enemy.bottom, 6, 14))
			enemy_shot_timer = 0

		for bullet in player_bullets[:]:
			bullet.y -= 550 * delta_time
			if bullet.bottom < 0:
				player_bullets.remove(bullet)
			elif bullet.colliderect(enemy):
				player_bullets.remove(bullet)
				score += 1
				enemy.centerx = WIDTH // 2

		for bullet in enemy_bullets[:]:
			bullet.y += 300 * delta_time
			if bullet.top > HEIGHT:
				enemy_bullets.remove(bullet)
			elif bullet.colliderect(player):
				enemy_bullets.remove(bullet)
				lives -= 1
				if lives <= 0:
					game_over = True

	screen.fill("#080b24")
	for star_x, star_y in stars:
		pygame.draw.circle(screen, "#536d9c", (star_x, star_y), 2)
	for x in range(0, WIDTH, 80):
		pygame.draw.line(screen, "#101942", (x, 0), (x, HEIGHT))
	for y in range(0, HEIGHT, 80):
		pygame.draw.line(screen, "#101942", (0, y), (WIDTH, y))

	draw_ship(player, "#28d7ff")
	draw_ship(enemy, "#ff4d9d", True)
	for bullet in player_bullets:
		pygame.draw.rect(screen, "white", bullet)
	for bullet in enemy_bullets:
		pygame.draw.rect(screen, "#ff9f43", bullet)

	info = font.render(f"Score: {score}    Lives: {lives}", True, "white")
	screen.blit(info, (15, 15))
	help_text = font.render("A/D or arrows: move   SPACE: shoot   R: restart", True, "#9fb1d4")
	screen.blit(help_text, (WIDTH // 2 - help_text.get_width() // 2, HEIGHT - 35))

	if game_over:
		message = big_font.render("GAME OVER", True, "white")
		restart = font.render("Press R to restart", True, "#28d7ff")
		screen.blit(message, (WIDTH // 2 - message.get_width() // 2, HEIGHT // 2 - 50))
		screen.blit(restart, (WIDTH // 2 - restart.get_width() // 2, HEIGHT // 2 + 20))

	pygame.display.flip()

pygame.quit()

