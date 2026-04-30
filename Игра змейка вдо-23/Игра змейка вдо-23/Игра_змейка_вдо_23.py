import pygame
import random
import sys


pygame.init()

WIDTH, HEIGHT = 800, 600
CELL_SIZE = 20
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE
FPS = 10


BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
GRAY = (128, 128, 128)


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("✨Приключения червяка ✨")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRAY, (x, 0), (x, HEIGHT), 1)
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRAY, (0, y), (WIDTH, y), 1)

def draw_snake(snake_body):
    for i, segment in enumerate(snake_body):
        x, y = segment
        color = GREEN if i == 0 else (0, 200 - i % 100, 0)  
        pygame.draw.rect(screen, color, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(screen, BLACK, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE), 2)

def draw_food(food_pos, food_type):
    x, y = food_pos
    if food_type == "normal":
        color = RED
    elif food_type == "golden":
        color = YELLOW
    else:  # blue
        color = BLUE
    
    pygame.draw.rect(screen, color, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
    
    if food_type != "normal":
        pygame.draw.circle(screen, WHITE, 
                          (x * CELL_SIZE + CELL_SIZE//2, y * CELL_SIZE + CELL_SIZE//2), 
                          CELL_SIZE//3)

def show_text(text, color, y_offset=0, size=36):
    font_obj = pygame.font.Font(None, size)
    text_surface = font_obj.render(text, True, color)
    text_rect = text_surface.get_rect(center=(WIDTH//2, HEIGHT//2 + y_offset))
    screen.blit(text_surface, text_rect)

def show_score(score, high_score):
    score_text = font.render(f"Очки: {score}", True, WHITE)
    high_text = font.render(f"Рекорд: {high_score}", True, WHITE)
    screen.blit(score_text, (10, 10))
    screen.blit(high_text, (10, 50))

def generate_food(snake_body):
    free_cells = []
    for x in range(GRID_WIDTH):
        for y in range(GRID_HEIGHT):
            if (x, y) not in snake_body:
                free_cells.append((x, y))
    
    if not free_cells:
        return None, None
    
    pos = random.choice(free_cells)
    rand = random.random()
    if rand < 0.7:
        food_type = "normal"
    elif rand < 0.9:
        food_type = "golden"
    else:
        food_type = "blue"
    
    return pos, food_type

def game_over_screen(score, high_score):
    screen.fill(BLACK)
    show_text("ИГРА ОКОНЧЕНА!", RED, -40, 50)
    show_text(f"Ваш счёт: {score}", WHITE, 10)
    show_text(f"Рекорд: {high_score}", YELLOW, 60)
    show_text("Нажмите ПРОБЕЛ чтобы играть снова", GREEN, 150, 28)
    show_text("Нажмите ESC чтобы выйти", GRAY, 200, 28)
    pygame.display.flip()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return True
                if event.key == pygame.K_ESCAPE:
                    return False
    return False

def main():
   
    snake_body = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
    direction = (1, 0)  
    next_direction = (1, 0)
    score = 0
    high_score = 0
    
    food_pos, food_type = generate_food(snake_body)
    
    running = True
    game_active = True
    
    while running:
        
        while game_active:
           
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    game_active = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP and direction != (0, 1):
                        next_direction = (0, -1)
                    elif event.key == pygame.K_DOWN and direction != (0, -1):
                        next_direction = (0, 1)
                    elif event.key == pygame.K_LEFT and direction != (1, 0):
                        next_direction = (-1, 0)
                    elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                        next_direction = (1, 0)
            
            direction = next_direction
            
            
            head_x, head_y = snake_body[0]
            new_head = (head_x + direction[0], head_y + direction[1])
            
            
            new_head = (new_head[0] % GRID_WIDTH, new_head[1] % GRID_HEIGHT)
            
            snake_body.insert(0, new_head)
            
           
            ate_food = (new_head == food_pos)
            
            if ate_food:
                if food_type == "normal":
                    score += 1
                elif food_type == "golden":
                    score += 3
                elif food_type == "blue":
                    score -= 1
                   
                    if len(snake_body) > 1:
                        snake_body.pop()
              
                food_pos, food_type = generate_food(snake_body)
                if food_pos is None:  
                    game_active = False
                    break
            else:
               
                snake_body.pop()
            
          
            if new_head in snake_body[1:]:
                game_active = False
                break
            
           
            if score > high_score:
                high_score = score
            
           
            screen.fill(BLACK)
            draw_grid()
            draw_snake(snake_body)
            if food_pos:
                draw_food(food_pos, food_type)
            show_score(score, high_score)
            
            pygame.display.flip()
            clock.tick(FPS + score // 5)  
        
        if not running:
            break
        
        restart = game_over_screen(score, high_score)
        if restart:
            # Сброс игры
            snake_body = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
            direction = (1, 0)
            next_direction = (1, 0)
            score = 0
            food_pos, food_type = generate_food(snake_body)
            game_active = True
        else:
            running = False
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()