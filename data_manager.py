import json
import os
import hashlib
from datetime import datetime
from typing import Dict, List, Tuple, Optional

class DataManager:
    """Handles user account and leaderboard persistence using JSON files."""
    
    def __init__(self, data_dir="game_data"):
        self.data_dir = data_dir
        self.users_file = os.path.join(data_dir, "users.json")
        self.scores_file = os.path.join(data_dir, "scores.json")
        
        # Create data directory if it doesn't exist
        if not os.path.exists(data_dir):
            os.makedirs(data_dir)
        
        # Initialize files if they don't exist
        self._initialize_files()
    
    def _initialize_files(self):
        """Create data files if they don't exist."""
        if not os.path.exists(self.users_file):
            self._save_users({})
        
        if not os.path.exists(self.scores_file):
            self._save_scores([])
    
    def _hash_password(self, password: str) -> str:
        """Hash a password using SHA-256."""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def _load_users(self) -> Dict:
        """Load users dictionary from JSON file."""
        try:
            with open(self.users_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}
    
    def _save_users(self, users: Dict):
        """Save users dictionary to JSON file."""
        with open(self.users_file, 'w', encoding='utf-8') as f:
            json.dump(users, f, indent=2, ensure_ascii=False)
    
    def _load_scores(self) -> List[Dict]:
        """Load leaderboard scores from JSON file."""
        try:
            with open(self.scores_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def _save_scores(self, scores: List[Dict]):
        """Save leaderboard scores to JSON file."""
        with open(self.scores_file, 'w', encoding='utf-8') as f:
            json.dump(scores, f, indent=2, ensure_ascii=False)
    
    def register_user(self, username: str, password: str) -> Tuple[bool, str]:
        """
        Register a new user account.
        Returns: (success: bool, message: str)
        """
        users = self._load_users()
        
        if username in users:
            return False, "שם משתמש כבר קיים"
        
        if len(username) < 3:
            return False, "שם משתמש חייב להיות לפחות 3 תווים"
        
        if len(password) < 4:
            return False, "סיסמה חייבת להיות לפחות 4 תווים"
        
        users[username] = {
            "password_hash": self._hash_password(password),
            "personal_high_score": 0
        }
        
        self._save_users(users)
        return True, "נרשמת בהצלחה"
    
    def login_user(self, username: str, password: str) -> Tuple[bool, str]:
        """
        Validate user login credentials.
        Returns: (success: bool, message: str)
        """
        users = self._load_users()
        
        if username not in users:
            return False, "שם משתמש או סיסמה לא נכונים"
        
        stored_hash = users[username]["password_hash"]
        if stored_hash != self._hash_password(password):
            return False, "שם משתמש או סיסמה לא נכונים"
        
        return True, "התחברת בהצלחה"
    
    def get_user_personal_score(self, username: str) -> int:
        """Get a user's personal high score."""
        users = self._load_users()
        if username in users:
            return users[username].get("personal_high_score", 0)
        return 0
    
    def save_game_score(self, username: str, score: int) -> Tuple[bool, bool]:
        """
        Save a game score.
        Returns: (is_new_personal_record: bool, is_top_5: bool)
        """
        users = self._load_users()
        scores = self._load_scores()
        
        # Update personal high score if this is better
        is_personal_record = False
        current_personal = users[username].get("personal_high_score", 0)
        if score > current_personal:
            users[username]["personal_high_score"] = score
            self._save_users(users)
            is_personal_record = True
        
        # Check if it's in top 5
        is_top_5 = len(scores) < 5 or score > scores[-1].get("score", 0)
        
        # Add to leaderboard if top 5
        if is_top_5:
            scores.append({
                "username": username,
                "score": score,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            # Sort by score descending and keep top 5
            scores.sort(key=lambda x: x["score"], reverse=True)
            scores = scores[:5]
            self._save_scores(scores)
        
        return is_personal_record, is_top_5
    
    def get_top_5_scores(self) -> List[Dict]:
        """Get the top 5 global scores."""
        scores = self._load_scores()
        return scores[:5]
    
    def get_user_scores(self, username: str) -> Dict:
        """Get a user's score statistics."""
        users = self._load_users()
        if username not in users:
            return {}
        
        personal_high = users[username].get("personal_high_score", 0)
        
        # Find user's best score in leaderboard
        scores = self._load_scores()
        user_top = next((s for s in scores if s["username"] == username), None)
        
        return {
            "personal_high_score": personal_high,
            "leaderboard_rank": None,
            "leaderboard_entry": user_top
        }
