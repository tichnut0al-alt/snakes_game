# משחק הנחש (Snake Game) - Python Implementation

## 📋 Project Overview

A complete Snake game implementation in Python with Tkinter GUI, featuring:
- ✅ User authentication system (registration & login)
- ✅ Persistent score tracking (JSON-based)
- ✅ Global leaderboard (Top 5 scores)
- ✅ Personal high scores per player
- ✅ Session management (no re-login between games)
- ✅ Game logic with collision detection
- ✅ Speed increases as snake grows
- ✅ Intuitive Tkinter UI with Hebrew support

## 🗂️ File Structure

```
c:\Users\אבי\
├── snake.py              # Entry point
├── app.py                # Main application controller
├── screens.py            # All UI screens
├── snake_game.py         # Game logic & mechanics
├── data_manager.py       # User accounts & leaderboard persistence
├── test_game.py          # Unit tests for core functionality
└── game_data/            # Auto-created directory for JSON data
    ├── users.json        # User accounts with hashed passwords
    └── scores.json       # Leaderboard scores
```

## 🚀 How to Run

### Requirements
- Python 3.7+
- Tkinter (usually included with Python)

### Running the Game
```bash
python snake.py
```

Or from VS Code:
1. Open `snake.py`
2. Click "Run Python File" (▶️) in the top-right corner
3. Or press `Ctrl+F5`

## 🎮 How to Play

### Login Screen
1. **First time?** Click "הרשם" (Register) to create an account
   - Username must be at least 3 characters
   - Password must be at least 4 characters
2. **Existing user?** Click "התחבר" (Login) with your credentials

### Game Screen
- **Arrow Keys** (↑↓←→) - Control the snake direction
- **P** - Pause game (feature ready for implementation)
- **ESC** - Exit game and return to menu

### Game Mechanics
- Eat 🍎 red food to grow and gain 10 points
- Snake gets faster with each apple eaten
- Game ends on collision with walls or yourself
- After losing, score is saved automatically

### Post-Game
1. **View Results** - Shows your final score and any records
2. **Play Again** - Start new game without re-login
3. **Leaderboard** - See Top 5 global scores + your personal high score
4. **Logout** - Return to login screen

## 📊 Data Structure

### users.json
```json
{
  "alice": {
    "password_hash": "sha256_hash_here",
    "personal_high_score": 150
  },
  "bob": {
    "password_hash": "sha256_hash_here",
    "personal_high_score": 200
  }
}
```

### scores.json (Top 5 Leaderboard)
```json
[
  {
    "username": "bob",
    "score": 200,
    "date": "2026-05-26 14:30:45"
  },
  {
    "username": "alice",
    "score": 150,
    "date": "2026-05-26 14:25:10"
  }
]
```

## 🧪 Testing

Run the test suite to validate all core functionality:

```bash
python test_game.py
```

This tests:
- User registration and login
- Data persistence
- Score management & leaderboard
- Snake movement & collision detection
- Food consumption & growth
- Speed progression

## 🏗️ Architecture

### Modular Design
- **DataManager** - Handles all file I/O and data operations
- **SnakeGame** - Encapsulates all game logic (independent of GUI)
- **Screen Classes** - UI components with screen manager pattern
- **SnakeGameApp** - Coordinates screens and manages game flow

### Screen Flow
```
LoginScreen (register/login)
    ↓
GameMenuScreen (play/leaderboard/logout)
    ├→ GameScreen (play game)
    │   ↓
    │ ResultScreen (see score, play again)
    │   ↓
    │ GameMenuScreen (without re-login)
    │
    └→ LeaderboardScreen (view scores)
        ↓
    GameMenuScreen
```

## 🔐 Security Notes

- Passwords are hashed using SHA-256 (basic security for demo)
- For production, consider: bcrypt, argon2, or similar
- Session management keeps user logged in during gameplay
- No sensitive data stored in plain text

## 🎨 UI Features

- Dark theme (#2c3e50) with contrasting colors
- Full Hebrew (RTL) language support
- Responsive grid-based game board (20x20)
- Real-time score and speed display
- Clear visual feedback for game state

## 🔧 Customization

### Adjust Game Board
Edit in `snake_game.py`:
```python
SnakeGame(board_width=20, board_height=20, base_speed=100)
```

### Change Colors
Edit color codes in `screens.py`:
- `#2c3e50` - Main background
- `#27ae60` - Success buttons
- `#e74c3c` - Food/error
- `#f39c12` - Highlights

### Modify Speed Increase
Edit `snake_game.py` `_increase_speed()` method:
```python
self.current_speed = max(50, self.base_speed - (self.apples_eaten * 5))
```

## 📝 Features Implemented

✅ Complete  
- User registration & authentication
- Login session management
- Score persistence (JSON files)
- Global leaderboard (Top 5)
- Personal high scores
- Snake game logic
- Collision detection
- Growth mechanics
- Speed progression
- Full Tkinter GUI
- Hebrew language support
- End-to-end game flow

## 🚧 Potential Enhancements

- [ ] Pause/Resume gameplay
- [ ] Multiple difficulty levels
- [ ] Sound effects
- [ ] Power-ups
- [ ] Game statistics (games played, average score)
- [ ] Database instead of JSON (SQLite)
- [ ] Network multiplayer
- [ ] Replay/replay viewing
- [ ] Achievements system

## 📞 Troubleshooting

**Q: Game doesn't start**  
A: Ensure Python 3.7+ is installed and Tkinter is available

**Q: Can't login**  
A: Check that `game_data/users.json` exists and is readable

**Q: Hebrew characters not displaying**  
A: Ensure your system supports UTF-8 (should be default on modern systems)

**Q: Game runs slowly**  
A: Lower the base_speed value (smaller = faster), or reduce snake size

## 📜 License

This is an educational project built for learning purposes.

---

**Built with:** Python 3 | Tkinter | JSON persistence

**Language:** Hebrew (עברית) with full RTL support
