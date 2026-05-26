import tkinter as tk
from tkinter import messagebox, scrolledtext
from abc import ABC, abstractmethod
from typing import Callable, Optional
from snake_game import SnakeGame, Direction
from data_manager import DataManager

class Screen(ABC):
    """Abstract base class for all screens."""
    
    def __init__(self, parent: tk.Tk, width=600, height=500):
        self.parent = parent
        self.width = width
        self.height = height
        self.frame = tk.Frame(parent)
        self.on_switch_screen: Optional[Callable] = None
    
    def show(self):
        """Display this screen."""
        self.frame.pack(fill=tk.BOTH, expand=True)
        self.parent.geometry(f"{self.width}x{self.height}")
    
    def hide(self):
        """Hide this screen."""
        self.frame.pack_forget()
    
    @abstractmethod
    def setup_ui(self):
        """Set up the UI components. Must be implemented by subclasses."""
        pass


class LoginScreen(Screen):
    """Login and registration screen."""
    
    def __init__(self, parent: tk.Tk, data_manager: DataManager):
        super().__init__(parent, width=400, height=350)
        self.data_manager = data_manager
        self.current_user: Optional[str] = None
        self.setup_ui()
    
    def setup_ui(self):
        """Create login UI."""
        self.frame.config(bg="#2c3e50")
        
        # Title
        title = tk.Label(self.frame, text="משחק הנחש", font=("Arial", 24, "bold"), 
                         bg="#2c3e50", fg="#ecf0f1")
        title.pack(pady=20)
        
        # Frame for login/register
        form_frame = tk.Frame(self.frame, bg="#34495e")
        form_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Username label and entry
        tk.Label(form_frame, text="שם משתמש:", bg="#34495e", fg="#ecf0f1", 
                font=("Arial", 11)).pack(pady=5)
        self.username_entry = tk.Entry(form_frame, width=25, font=("Arial", 11))
        self.username_entry.pack(pady=5)
        
        # Password label and entry
        tk.Label(form_frame, text="סיסמה:", bg="#34495e", fg="#ecf0f1", 
                font=("Arial", 11)).pack(pady=5)
        self.password_entry = tk.Entry(form_frame, width=25, font=("Arial", 11), show="*")
        self.password_entry.pack(pady=5)
        
        # Message label
        self.message_label = tk.Label(form_frame, text="", bg="#34495e", fg="#f39c12", 
                                      font=("Arial", 9), wraplength=300)
        self.message_label.pack(pady=10)
        
        # Buttons frame
        button_frame = tk.Frame(form_frame, bg="#34495e")
        button_frame.pack(pady=15)
        
        tk.Button(button_frame, text="התחבר", command=self._login, 
                 bg="#27ae60", fg="#ecf0f1", font=("Arial", 11), width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="הרשם", command=self._register, 
                 bg="#2980b9", fg="#ecf0f1", font=("Arial", 11), width=12).pack(side=tk.LEFT, padx=5)
    
    def _login(self):
        """Handle login."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if not username or not password:
            self.message_label.config(text="אנא הזן שם משתמש וסיסמה", fg="#e74c3c")
            return
        
        success, message = self.data_manager.login_user(username, password)
        if success:
            self.current_user = username
            self.message_label.config(text=message, fg="#27ae60")
            self.parent.after(500, lambda: self.on_switch_screen("game_menu", {"username": username}))
        else:
            self.message_label.config(text=message, fg="#e74c3c")
    
    def _register(self):
        """Handle registration."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if not username or not password:
            self.message_label.config(text="אנא הזן שם משתמש וסיסמה", fg="#e74c3c")
            return
        
        success, message = self.data_manager.register_user(username, password)
        self.message_label.config(text=message, fg="#27ae60" if success else "#e74c3c")
        
        if success:
            self.username_entry.delete(0, tk.END)
            self.password_entry.delete(0, tk.END)
    
    def reset(self):
        """Reset form for next use."""
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.message_label.config(text="")


class GameMenuScreen(Screen):
    """Menu screen after login."""
    
    def __init__(self, parent: tk.Tk, data_manager: DataManager):
        super().__init__(parent, width=500, height=400)
        self.data_manager = data_manager
        self.username = None
        self.setup_ui()
    
    def setup_ui(self):
        """Create menu UI."""
        self.frame.config(bg="#2c3e50")
        
        tk.Label(self.frame, text="תפריט ראשי", font=("Arial", 24, "bold"), 
                bg="#2c3e50", fg="#ecf0f1").pack(pady=20)
        
        # Display username and personal score
        self.info_label = tk.Label(self.frame, text="", font=("Arial", 12), 
                                   bg="#2c3e50", fg="#ecf0f1")
        self.info_label.pack(pady=10)
        
        # Buttons frame
        button_frame = tk.Frame(self.frame, bg="#2c3e50")
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="משחק חדש", command=lambda: self.on_switch_screen("game", {"username": self.username}),
                 bg="#27ae60", fg="#ecf0f1", font=("Arial", 12), width=20, height=2).pack(pady=10)
        
        tk.Button(button_frame, text="לוח תוצאות", command=lambda: self.on_switch_screen("leaderboard", {}),
                 bg="#2980b9", fg="#ecf0f1", font=("Arial", 12), width=20, height=2).pack(pady=10)
        
        tk.Button(button_frame, text="התנתק", command=lambda: self.on_switch_screen("login", {}),
                 bg="#c0392b", fg="#ecf0f1", font=("Arial", 12), width=20, height=2).pack(pady=10)
    
    def set_username(self, username: str):
        """Set current username and update display."""
        self.username = username
        personal_score = self.data_manager.get_user_personal_score(username)
        self.info_label.config(text=f"ברוכים הבאים, {username}\nהציון הגבוה שלך: {personal_score}")


class GameScreen(Screen):
    """The main game screen."""
    
    def __init__(self, parent: tk.Tk, data_manager: DataManager):
        super().__init__(parent, width=700, height=750)
        self.data_manager = data_manager
        self.username: Optional[str] = None
        self.game: Optional[SnakeGame] = None
        self.running = False
        self.setup_ui()
    
    def setup_ui(self):
        """Create game UI."""
        self.frame.config(bg="#2c3e50")
        
        # Header
        header_frame = tk.Frame(self.frame, bg="#34495e")
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.score_label = tk.Label(header_frame, text="ציון: 0", font=("Arial", 14, "bold"),
                                    bg="#34495e", fg="#f1c40f")
        self.score_label.pack(side=tk.LEFT, padx=10)
        
        self.speed_label = tk.Label(header_frame, text="מהירות: 100ms", font=("Arial", 14),
                                    bg="#34495e", fg="#ecf0f1")
        self.speed_label.pack(side=tk.LEFT, padx=10)
        
        # Canvas for game board
        self.canvas = tk.Canvas(self.frame, width=600, height=600, bg="#1a252f", 
                               highlightthickness=2, highlightbackground="#7f8c8d")
        self.canvas.pack(pady=10)
        
        # Info label
        self.info_label = tk.Label(self.frame, text="השתמש בחצים כדי לשלוט בנחש\nעצור: P | יציאה: ESC",
                                  font=("Arial", 10), bg="#2c3e50", fg="#bdc3c7")
        self.info_label.pack(pady=5)
    
    def start_game(self, username: str):
        """Start a new game."""
        self.username = username
        self.game = SnakeGame(board_width=20, board_height=20, base_speed=100)
        self.running = True
        self._game_loop()
    
    def _game_loop(self):
        """Main game loop."""
        if not self.running or not self.game or self.game.is_game_over():
            if self.game and self.game.is_game_over():
                self.running = False
                self._end_game()
            return
        
        # Move snake
        self.game.move()
        
        # Render
        self._render_game()
        
        # Schedule next iteration
        self.parent.after(self.game.current_speed, self._game_loop)
    
    def _render_game(self):
        """Render the current game state."""
        self.canvas.delete("all")
        
        state = self.game.get_game_state()
        cell_size = 600 // 20
        
        # Draw grid background
        for i in range(21):
            self.canvas.create_line(0, i * cell_size, 600, i * cell_size, 
                                   fill="#34495e", width=1)
            self.canvas.create_line(i * cell_size, 0, i * cell_size, 600, 
                                   fill="#34495e", width=1)
        
        # Draw food
        if state["food"]:
            fx, fy = state["food"]
            self.canvas.create_oval(fx * cell_size + 2, fy * cell_size + 2,
                                   (fx + 1) * cell_size - 2, (fy + 1) * cell_size - 2,
                                   fill="#e74c3c", outline="#c0392b", width=2)
        
        # Draw snake
        for i, (x, y) in enumerate(state["snake"]):
            color = "#27ae60" if i == 0 else "#2ecc71"  # Head darker
            self.canvas.create_rectangle(x * cell_size + 1, y * cell_size + 1,
                                        (x + 1) * cell_size - 1, (y + 1) * cell_size - 1,
                                        fill=color, outline="#229954", width=1)
        
        # Update labels
        self.score_label.config(text=f"ציון: {state['score']}")
        self.speed_label.config(text=f"מהירות: {state['current_speed']}ms")
    
    def _end_game(self):
        """End the game and switch to result screen."""
        final_score = self.game.get_score()
        self.on_switch_screen("result", {"username": self.username, "score": final_score})
    
    def handle_key_press(self, event):
        """Handle keyboard input."""
        if not self.game:
            return
        
        key = event.keysym.lower()
        if key == "up":
            self.game.set_direction(Direction.UP)
        elif key == "down":
            self.game.set_direction(Direction.DOWN)
        elif key == "left":
            self.game.set_direction(Direction.LEFT)
        elif key == "right":
            self.game.set_direction(Direction.RIGHT)
        elif key == "p":
            self._toggle_pause()
        elif key == "escape":
            self.running = False
            self.on_switch_screen("game_menu", {})
    
    def _toggle_pause(self):
        """Toggle game pause (not implemented yet)."""
        pass


class ResultScreen(Screen):
    """Screen showing game result."""
    
    def __init__(self, parent: tk.Tk, data_manager: DataManager):
        super().__init__(parent, width=500, height=400)
        self.data_manager = data_manager
        self.username: Optional[str] = None
        self.score: int = 0
        self.setup_ui()
    
    def setup_ui(self):
        """Create result UI."""
        self.frame.config(bg="#2c3e50")
        
        self.title_label = tk.Label(self.frame, text="משחק הסתיים!", font=("Arial", 24, "bold"),
                                   bg="#2c3e50", fg="#ecf0f1")
        self.title_label.pack(pady=20)
        
        # Score display
        self.score_frame = tk.Frame(self.frame, bg="#34495e")
        self.score_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        tk.Label(self.score_frame, text="הציון שלך:", font=("Arial", 16),
                bg="#34495e", fg="#ecf0f1").pack(pady=10)
        
        self.score_label = tk.Label(self.score_frame, text="0", font=("Arial", 32, "bold"),
                                   bg="#34495e", fg="#f39c12")
        self.score_label.pack(pady=10)
        
        self.message_label = tk.Label(self.score_frame, text="", font=("Arial", 12),
                                     bg="#34495e", fg="#ecf0f1")
        self.message_label.pack(pady=10)
        
        # Buttons
        button_frame = tk.Frame(self.frame, bg="#2c3e50")
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="משחק חדש", command=lambda: self.on_switch_screen("game_menu", {}),
                 bg="#27ae60", fg="#ecf0f1", font=("Arial", 12), width=15).pack(pady=5)
        
        tk.Button(button_frame, text="לוח תוצאות", command=lambda: self.on_switch_screen("leaderboard", {}),
                 bg="#2980b9", fg="#ecf0f1", font=("Arial", 12), width=15).pack(pady=5)
        
        tk.Button(button_frame, text="התנתק", command=lambda: self.on_switch_screen("login", {}),
                 bg="#c0392b", fg="#ecf0f1", font=("Arial", 12), width=15).pack(pady=5)
    
    def show_result(self, username: str, score: int):
        """Display result after game ends."""
        self.username = username
        self.score = score
        self.score_label.config(text=str(score))
        
        # Save score
        is_personal_record, is_top_5 = self.data_manager.save_game_score(username, score)
        
        # Show message
        message = ""
        if is_personal_record and is_top_5:
            message = "🎉 ריקורד אישי חדש וקדם לליגה המובילה!"
        elif is_personal_record:
            message = "🎉 ריקורד אישי חדש!"
        elif is_top_5:
            message = "⭐ קדמת לליגה המובילה!"
        else:
            message = "טוב עשית!"
        
        self.message_label.config(text=message)


class LeaderboardScreen(Screen):
    """Screen showing leaderboard and personal scores."""
    
    def __init__(self, parent: tk.Tk, data_manager: DataManager):
        super().__init__(parent, width=600, height=600)
        self.data_manager = data_manager
        self.username: Optional[str] = None
        self.setup_ui()
    
    def setup_ui(self):
        """Create leaderboard UI."""
        self.frame.config(bg="#2c3e50")
        
        tk.Label(self.frame, text="לוח תוצאות", font=("Arial", 24, "bold"),
                bg="#2c3e50", fg="#ecf0f1").pack(pady=15)
        
        # Top 5 section
        tk.Label(self.frame, text="TOP 5 עולמי", font=("Arial", 14, "bold"),
                bg="#2c3e50", fg="#f39c12").pack(pady=10)
        
        self.top5_text = tk.Text(self.frame, height=6, width=50, font=("Courier", 11),
                                bg="#34495e", fg="#ecf0f1", state=tk.DISABLED)
        self.top5_text.pack(padx=20, pady=5)
        
        # Personal section
        tk.Label(self.frame, text="הציון הגבוה שלך", font=("Arial", 14, "bold"),
                bg="#2c3e50", fg="#f39c12").pack(pady=10)
        
        self.personal_label = tk.Label(self.frame, text="", font=("Arial", 12),
                                       bg="#2c3e50", fg="#ecf0f1")
        self.personal_label.pack(pady=5)
        
        # Back button
        tk.Button(self.frame, text="חזור", command=lambda: self.on_switch_screen("game_menu", {}),
                 bg="#2980b9", fg="#ecf0f1", font=("Arial", 12), width=20).pack(pady=15)
    
    def show_leaderboard(self, username: str):
        """Display leaderboard with user info."""
        self.username = username
        
        # Get top 5
        top_5 = self.data_manager.get_top_5_scores()
        
        # Display top 5
        self.top5_text.config(state=tk.NORMAL)
        self.top5_text.delete(1.0, tk.END)
        
        if top_5:
            text_content = ""
            for i, entry in enumerate(top_5, 1):
                text_content += f"{i}. {entry['username']:<15} {entry['score']:>5}\n"
            self.top5_text.insert(1.0, text_content)
        else:
            self.top5_text.insert(1.0, "אין ציונים עדיין")
        
        self.top5_text.config(state=tk.DISABLED)
        
        # Display personal score
        personal_score = self.data_manager.get_user_personal_score(username)
        self.personal_label.config(text=f"הציון הגבוה שלך: {personal_score}")
