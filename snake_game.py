#!/usr/bin/env python3
"""
Snake Game - A classic snake game implementation for Ubuntu/Linux
Controls: Arrow keys to move, ESC to quit
"""

import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE

# Colors (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
DARK_GREEN = (0, 200, 0)
BLUE = (0, 0, 255)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class Snake:
    def __init__(self):
        self.length = 3
        self.positions = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = RIGHT
        self.color = GREEN
        self.grow = False
        
    def get_head_position(self):
        return self.positions[0]
    
    def update(self):
        cur = self.get_head_position()
        x, y = self.direction
        new = ((cur[0] + x) % GRID_WIDTH, (cur[1] + y) % GRID_HEIGHT)
        
        if new in self.positions[2:]:
            return False  # Game over - snake hit itself
        
        self.positions.insert(0, new)
        
        if not self.grow:
            self.positions.pop()
        else:
            self.grow = False
            self.length += 1
        
        return True
    
    def reset(self):
        self.length = 3
        self.positions = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = RIGHT
        self.grow = False
    
    def render(self, surface):
        for i, p in enumerate(self.positions):
            r = pygame.Rect((p[0] * GRID_SIZE, p[1] * GRID_SIZE), (GRID_SIZE, GRID_SIZE))
            if i == 0:
                pygame.draw.rect(surface, DARK_GREEN, r)
                pygame.draw.rect(surface, GREEN, r, 1)
            else:
                pygame.draw.rect(surface, self.color, r)
                pygame.draw.rect(surface, DARK_GREEN, r, 1)

class Food:
    def __init__(self):
        self.position = (0, 0)
        self.color = RED
        self.randomize_position()
    
    def randomize_position(self):
        self.position = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
    
    def render(self, surface):
        r = pygame.Rect((self.position[0] * GRID_SIZE, self.position[1] * GRID_SIZE), 
                       (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(surface, self.color, r)
        pygame.draw.rect(surface, WHITE, r, 1)

def main():
    # Set up the game window
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption('Snake Game - Ubuntu Compatible')
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    small_font = pygame.font.Font(None, 24)
    
    # Initialize game objects
    snake = Snake()
    food = Food()
    
    # Make sure food doesn't spawn on snake
    while food.position in snake.positions:
        food.randomize_position()
    
    score = 0
    game_over = False
    paused = False
    
    # Game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_SPACE and game_over:
                    # Restart game
                    snake.reset()
                    food.randomize_position()
                    while food.position in snake.positions:
                        food.randomize_position()
                    score = 0
                    game_over = False
                elif event.key == pygame.K_p and not game_over:
                    paused = not paused
                elif not game_over and not paused:
                    # Direction controls
                    if event.key == pygame.K_UP and snake.direction != DOWN:
                        snake.direction = UP
                    elif event.key == pygame.K_DOWN and snake.direction != UP:
                        snake.direction = DOWN
                    elif event.key == pygame.K_LEFT and snake.direction != RIGHT:
                        snake.direction = LEFT
                    elif event.key == pygame.K_RIGHT and snake.direction != LEFT:
                        snake.direction = RIGHT
        
        if not game_over and not paused:
            # Update snake
            if not snake.update():
                game_over = True
            
            # Check if snake ate food
            if snake.get_head_position() == food.position:
                snake.grow = True
                score += 10
                food.randomize_position()
                # Make sure food doesn't spawn on snake
                while food.position in snake.positions:
                    food.randomize_position()
        
        # Render
        screen.fill(BLACK)
        
        if not game_over:
            snake.render(screen)
            food.render(screen)
        else:
            # Game over screen
            game_over_text = font.render('GAME OVER', True, WHITE)
            score_text = font.render(f'Final Score: {score}', True, WHITE)
            restart_text = small_font.render('Press SPACE to restart or ESC to quit', True, WHITE)
            
            screen.blit(game_over_text, (WINDOW_WIDTH // 2 - 100, WINDOW_HEIGHT // 2 - 60))
            screen.blit(score_text, (WINDOW_WIDTH // 2 - 120, WINDOW_HEIGHT // 2 - 20))
            screen.blit(restart_text, (WINDOW_WIDTH // 2 - 180, WINDOW_HEIGHT // 2 + 20))
        
        if paused and not game_over:
            pause_text = font.render('PAUSED - Press P to continue', True, WHITE)
            screen.blit(pause_text, (WINDOW_WIDTH // 2 - 180, WINDOW_HEIGHT // 2))
        
        # Display score
        score_display = small_font.render(f'Score: {score}', True, WHITE)
        screen.blit(score_display, (10, 10))
        
        # Display instructions
        if not game_over:
            instructions = small_font.render('Arrow Keys: Move | P: Pause | ESC: Quit', True, WHITE)
            screen.blit(instructions, (10, WINDOW_HEIGHT - 30))
        
        pygame.display.update()
        clock.tick(10)  # Control game speed (10 FPS for classic feel)

if __name__ == '__main__':
    main()

