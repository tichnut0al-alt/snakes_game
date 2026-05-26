import tkinter as tk
from typing import Dict, Optional
from data_manager import DataManager
from screens import (
    LoginScreen, GameMenuScreen, GameScreen, 
    ResultScreen, LeaderboardScreen
)

class SnakeGameApp:
    """Main application controller managing screens and game flow."""
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("משחק הנחש")
        self.root.resizable(False, False)
        
        # Initialize data manager
        self.data_manager = DataManager()
        
        # Current logged-in user (stays in memory between games)
        self.current_user: Optional[str] = None
        
        # Initialize screens
        self.screens: Dict[str, tk.Frame] = {}
        self._initialize_screens()
        
        # Bind keyboard events globally
        self.root.bind("<Up>", self._on_key_press)
        self.root.bind("<Down>", self._on_key_press)
        self.root.bind("<Left>", self._on_key_press)
        self.root.bind("<Right>", self._on_key_press)
        self.root.bind("<p>", self._on_key_press)
        self.root.bind("<P>", self._on_key_press)
        self.root.bind("<Escape>", self._on_key_press)
        
        # Start with login screen
        self._switch_screen("login", {})
    
    def _initialize_screens(self):
        """Initialize all screen objects."""
        # Login Screen
        self.login_screen = LoginScreen(self.root, self.data_manager)
        self.login_screen.on_switch_screen = self._switch_screen
        self.screens["login"] = self.login_screen
        
        # Game Menu Screen
        self.game_menu_screen = GameMenuScreen(self.root, self.data_manager)
        self.game_menu_screen.on_switch_screen = self._switch_screen
        self.screens["game_menu"] = self.game_menu_screen
        
        # Game Screen
        self.game_screen = GameScreen(self.root, self.data_manager)
        self.game_screen.on_switch_screen = self._switch_screen
        self.screens["game"] = self.game_screen
        
        # Result Screen
        self.result_screen = ResultScreen(self.root, self.data_manager)
        self.result_screen.on_switch_screen = self._switch_screen
        self.screens["result"] = self.result_screen
        
        # Leaderboard Screen
        self.leaderboard_screen = LeaderboardScreen(self.root, self.data_manager)
        self.leaderboard_screen.on_switch_screen = self._switch_screen
        self.screens["leaderboard"] = self.leaderboard_screen
    
    def _switch_screen(self, screen_name: str, params: Dict):
        """Switch to a different screen."""
        # Hide all screens
        for screen in self.screens.values():
            screen.hide()
        
        # Handle logout
        if screen_name == "login":
            self.current_user = None
            self.login_screen.reset()
        
        # Handle screen-specific setup
        if screen_name == "game_menu":
            username = params.get("username", self.current_user)
            if username:
                self.current_user = username
                self.game_menu_screen.set_username(username)
        
        elif screen_name == "game":
            username = params.get("username", self.current_user)
            if username:
                self.current_user = username
                self.game_screen.start_game(username)
        
        elif screen_name == "result":
            username = params.get("username", self.current_user)
            score = params.get("score", 0)
            if username:
                self.result_screen.show_result(username, score)
        
        elif screen_name == "leaderboard":
            username = self.current_user
            if username:
                self.leaderboard_screen.show_leaderboard(username)
        
        # Show the new screen
        if screen_name in self.screens:
            self.screens[screen_name].show()
    
    def _on_key_press(self, event):
        """Handle global key press events."""
        # Forward to game screen if it's active
        if self.game_screen.frame.winfo_viewable():
            self.game_screen.handle_key_press(event)

def main():
    """Main entry point."""
    root = tk.Tk()
    app = SnakeGameApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
