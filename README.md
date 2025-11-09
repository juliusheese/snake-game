# Snake Game - Ubuntu Compatible

A classic Snake game implementation in Python using Pygame, designed to work on Ubuntu and other Linux distributions.

## Features

- Classic snake gameplay
- Score tracking
- Game over detection
- Pause functionality
- Smooth controls
- Modern, clean interface

## Requirements

- Python 3.6 or higher
- Pygame library

## Installation

### On Ubuntu/Debian:

1. Install Python (if not already installed):
```bash
sudo apt update
sudo apt install python3 python3-pip
```

2. Install Pygame:
```bash
pip3 install -r requirements.txt
```

Or install directly:
```bash
pip3 install pygame
```

## How to Run

```bash
python3 snake_game.py
```

Or make it executable and run directly:
```bash
chmod +x snake_game.py
./snake_game.py
```

## Controls

- **Arrow Keys**: Move the snake (Up, Down, Left, Right)
- **P**: Pause/Unpause the game
- **SPACE**: Restart after game over
- **ESC**: Quit the game

## Game Rules

1. Control the snake using arrow keys
2. Eat the red food to grow and increase your score
3. Avoid hitting yourself
4. The snake wraps around the screen edges
5. Each food item gives you 10 points

## Troubleshooting

If you encounter any issues:

1. **Pygame not found**: Make sure pygame is installed:
   ```bash
   pip3 install pygame
   ```

2. **Display issues**: If running on a headless server, you'll need an X server or use X11 forwarding for SSH connections.

3. **Permission denied**: Make the file executable:
   ```bash
   chmod +x snake_game.py
   ```

Enjoy the game!

