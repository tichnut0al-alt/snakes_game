import random
from enum import Enum
from typing import List, Tuple

class Direction(Enum):
    """Direction enum for snake movement."""
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

class SnakeGame:
    """Manages the Snake game logic: board state, collision, growth, and speed."""
    
    def __init__(self, board_width=20, board_height=20, base_speed=100):
        """
        Initialize the Snake game.
        
        Args:
            board_width: Width of the game board in cells
            board_height: Height of the game board in cells
            base_speed: Base game speed in milliseconds between moves
        """
        self.board_width = board_width
        self.board_height = board_height
        self.base_speed = base_speed
        self.current_speed = base_speed
        
        # Initialize snake in the middle of the board
        start_x = board_width // 2
        start_y = board_height // 2
        self.snake = [(start_x, start_y)]  # List of (x, y) segments
        
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT
        self.food = None
        self.score = 0
        self.apples_eaten = 0
        self.game_over = False
        
        # Spawn initial food
        self._spawn_food()
    
    def _spawn_food(self):
        """Spawn food at a random location not occupied by the snake."""
        while True:
            x = random.randint(0, self.board_width - 1)
            y = random.randint(0, self.board_height - 1)
            if (x, y) not in self.snake:
                self.food = (x, y)
                break
    
    def set_direction(self, direction: Direction):
        """
        Set the next direction (queued to prevent rapid reversals).
        Only allows non-opposite directions.
        """
        # Prevent snake from reversing into itself
        opposite_moves = {
            Direction.UP: Direction.DOWN,
            Direction.DOWN: Direction.UP,
            Direction.LEFT: Direction.RIGHT,
            Direction.RIGHT: Direction.LEFT
        }
        
        if direction != opposite_moves[self.direction]:
            self.next_direction = direction
    
    def move(self) -> bool:
        """
        Execute one move of the snake.
        Returns: True if game continues, False if game over
        """
        if self.game_over:
            return False
        
        # Update current direction with queued direction
        self.direction = self.next_direction
        
        # Calculate new head position
        head_x, head_y = self.snake[0]
        dx, dy = self.direction.value
        new_head = (head_x + dx, head_y + dy)
        
        # Check collision with walls
        if not (0 <= new_head[0] < self.board_width and 0 <= new_head[1] < self.board_height):
            self.game_over = True
            return False
        
        # Check collision with self
        if new_head in self.snake:
            self.game_over = True
            return False
        
        # Add new head
        self.snake.insert(0, new_head)
        
        # Check if food eaten
        if new_head == self.food:
            self.score += 10
            self.apples_eaten += 1
            self._increase_speed()
            self._spawn_food()
        else:
            # Remove tail if no food eaten
            self.snake.pop()
        
        return True
    
    def _increase_speed(self):
        """Increase game speed as snake eats more apples."""
        # Speed increases by 5ms per apple, with a minimum of 50ms
        self.current_speed = max(50, self.base_speed - (self.apples_eaten * 5))
    
    def get_game_state(self) -> dict:
        """Return current game state for rendering."""
        return {
            "snake": self.snake.copy(),
            "food": self.food,
            "score": self.score,
            "apples_eaten": self.apples_eaten,
            "game_over": self.game_over,
            "current_speed": self.current_speed
        }
    
    def is_game_over(self) -> bool:
        """Check if the game has ended."""
        return self.game_over
    
    def get_score(self) -> int:
        """Get current score."""
        return self.score
