import pygame, os, random

# make sure vs code doesnt pull anything wierd
os.chdir(os.path.dirname(__file__))


def load_high_score():
    try:
        with open("highscore.txt", "r") as f:
            return int(f.read())
    except:
        return 0

def save_high_score(high_score):
    with open("highscore.txt", "w") as f:
        f.write(str(high_score))

def draw_base():
    screen.blit(base, (base_pos, 900))
    screen.blit(base, (base_pos + 576, 900))

def create_pipe():
    random_pipe_pos = random.choice(pipe_height)
    bottom_pipe = current_pipe.get_rect(midtop=(700, random_pipe_pos))
    top_pipe = current_pipe.get_rect(midbottom=(700, random_pipe_pos - 300))
    return bottom_pipe, top_pipe

def move_pipe(pipes):
    for pipe in pipes:
        pipe.centerx -= 5
    return pipes

def draw_pipe(pipes):
    for pipe in pipes:
        if pipe.bottom >= 1024:
            screen.blit(current_pipe, pipe)
        else:
            flip_pipe = pygame.transform.flip(current_pipe, False, True)
            screen.blit(flip_pipe, pipe)

def collision(pipes):
    for pipe in pipes:
        if bird_rect.colliderect(pipe):
            hit_sound.play()
            return False
    if bird_rect.top <= -100 or bird_rect.bottom >= 900:
        death_sound.play()
        return False
    return True

def rotate_bird(bird1):
    new_bird = pygame.transform.rotozoom(bird1, -bird_movement * 3, 1)
    return new_bird

def bird_animation():
    new_bird = bird_ani[index]
    new_bird_rect = new_bird.get_rect(center=(100, bird_rect.centery))
    return new_bird, new_bird_rect

def display_score():
    score_screen = font.render(f"Score: {int(score)}", True, (255, 255, 255))
    score_rect = score_screen.get_rect(center=(288, 100))
    screen.blit(score_screen, score_rect)

def display_high_score():
    high_score_text = font.render(f"High Score: {int(high_score)}", True, (255, 255, 255))
    high_score_rect = high_score_text.get_rect(center=(288, 950))  # bottom center
    screen.blit(high_score_text, high_score_rect)

def game_over_screen():
    # GAME OVER
    game_over_text = font.render("GAME OVER", True, (255, 0, 0))
    game_over_rect = game_over_text.get_rect(center=(288, 200))  # top center
    screen.blit(game_over_text, game_over_rect)

    # Current score
    score_text = font.render(f"Score: {int(score)}", True, (255, 255, 255))
    score_rect = score_text.get_rect(center=(288, 400))
    screen.blit(score_text, score_rect)

    # High score
    high_score_text = font.render(f"High Score: {int(high_score)}", True, (255, 255, 255))
    high_score_rect = high_score_text.get_rect(center=(288, 480))
    screen.blit(high_score_text, high_score_rect)

    # Restart hint
    restart_text = font.render("Press SPACE to Restart", True, (255, 255, 255))
    restart_rect = restart_text.get_rect(center=(288, 560))
    screen.blit(restart_text, restart_rect)


pygame.init()
screen = pygame.display.set_mode((576, 1024))
clock = pygame.time.Clock()
pygame.display.set_caption("Flapp Bird")
font = pygame.font.Font("assests/graphics/04B_19__.TTF", 45)

icon = pygame.transform.scale(pygame.image.load("assests/graphics/logo.png"), (100, 100))
pygame.display.set_icon(icon)

# BACKGROUNDS
bg_day = pygame.transform.scale2x(pygame.image.load("assests/graphics/background-day.png"))
bg_night = pygame.transform.scale2x(pygame.image.load("assests/graphics/background-night.png"))

# BASE
base = pygame.transform.scale2x(pygame.image.load("assests/graphics/base.png"))

# PIPES
pipe_green = pygame.transform.scale2x(pygame.image.load("assests/graphics/pipe-green.png"))
pipe_red = pygame.transform.scale2x(pygame.image.load("assests/graphics/pipe-red.png"))
pipe_list = []
spawnpipe = pygame.USEREVENT
pygame.time.set_timer(spawnpipe, 1200)
pipe_height = [400, 600, 800]

# BIRD ANIMATION
bird_down = pygame.transform.scale2x(pygame.image.load("assests/graphics/bluebird-downflap.png"))
bird_mid = pygame.transform.scale2x(pygame.image.load("assests/graphics/bluebird-midflap.png"))
bird_up = pygame.transform.scale2x(pygame.image.load("assests/graphics/bluebird-upflap.png"))
bird_ani = [bird_down, bird_mid, bird_up]
index = 0
bird_screen = bird_ani[index]
bird_rect = bird_screen.get_rect(center=(100, 512))
birdflap = pygame.USEREVENT + 1
pygame.time.set_timer(birdflap, 200)

# MESSAGE IMAGE
message = pygame.transform.scale2x(pygame.image.load("assests/graphics/message.png"))

# SOUNDS
flap_sound = pygame.mixer.Sound("assests/Audio/wing.ogg")
death_sound = pygame.mixer.Sound("assests/Audio/die.wav")
point_sound = pygame.mixer.Sound("assests/Audio/point.ogg")
hit_sound = pygame.mixer.Sound("assests/Audio/hit.ogg")

# GAME VARIABLES
base_pos = 0
gravity = 0.25
bird_movement = 0
game_on = True
game_active = False
score = 0
high_score = load_high_score()
scored_pipes = []

# THEME VARIABLES
current_bg = bg_day
next_bg = bg_night
current_pipe = pipe_green
next_pipe = pipe_red
theme_day = True  # start with day
fade_alpha = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not game_active:
                    # first time pressing space starts the game
                    game_active = True
                    game_on = True
                    pipe_list.clear()
                    bird_rect.center = (100, 512)
                    bird_movement = 0
                    score = 0
                    scored_pipes.clear()
                elif game_on:
                    # bird flapping
                    bird_movement = -9
                    flap_sound.play()
                else:
                    # restart after game over
                    game_on = True
                    pipe_list.clear()
                    bird_rect.center = (100, 512)
                    bird_movement = 0
                    score = 0
                    scored_pipes.clear()

        if event.type == spawnpipe and game_active and game_on:
            pipe_list.extend(create_pipe())

        if event.type == birdflap and game_active:
            if index < 2:
                index += 1
            else:
                index = 0
            bird_screen, bird_rect = bird_animation()

    # BACKGROUND + FADE
    screen.blit(current_bg, (0, 0))
    if fade_alpha > 0:
        fade_surface = next_bg.copy()
        fade_surface.set_alpha(255 - fade_alpha)
        screen.blit(fade_surface, (0, 0))
        fade_alpha -= 5
        if fade_alpha <= 0:
            current_bg = next_bg
            current_pipe = next_pipe

    if not game_active:
        # MENU SCREEN
        screen.blit(message, (100, 200))  # adjust position
        display_high_score()

    else:
        if game_on:
            # BIRD
            bird_movement += gravity
            tilt_bird = rotate_bird(bird_screen)
            bird_rect.centery += bird_movement
            screen.blit(tilt_bird, bird_rect)
            game_on = collision(pipe_list)

            # PIPES
            pipe_list = move_pipe(pipe_list)
            draw_pipe(pipe_list)

            # SCORING
            for pipe in pipe_list:
                if pipe.bottom >= 1024 and pipe.centerx < bird_rect.centerx and pipe not in scored_pipes:
                    score += 1
                    point_sound.play()
                    scored_pipes.append(pipe)

                    # THEME SWITCHING every 10 points
                    if score % 10 == 0:
                        if theme_day:
                            next_bg = bg_night
                            next_pipe = pipe_red
                        else:
                            next_bg = bg_day
                            next_pipe = pipe_green
                        theme_day = not theme_day
                        fade_alpha = 255

            display_score()

        else:
            # GAME OVER SCREEN
            high_score = max(high_score, score)
            save_high_score(high_score)
            game_over_screen()

    # BASE
    base_pos -= 1
    draw_base()
    if base_pos <= -576:
        base_pos = 0

    if game_on and game_active:
        display_high_score()

    pygame.display.update()
    clock.tick(120)

pygame.quit()